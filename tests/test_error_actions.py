import unittest
from unittest.mock import Mock, patch
import error_actions
from wan_core import TaskError
import i18n


def _has_tk():
    try:
        import tkinter  # noqa: F401
        return True
    except ModuleNotFoundError:
        return False


class RecoveryTests(unittest.TestCase):
    def test_all_locales(self):
        for pack in (i18n.ZH, i18n.EN, i18n.ES, i18n.PT):
            for key in ('topup_btn', 'relogin_btn', 'quota_continue', 'session_expired'):
                self.assertTrue(pack[key])
        self.assertEqual(i18n.ZH['quota_continue'], '积分不够了，充值后可以继续')
        self.assertEqual(i18n.ZH['session_expired'], '登录已过期，请重新登录')
        self.assertEqual(i18n.EN['quota_continue'], 'Credits are insufficient. Top up to continue.')
        self.assertEqual(i18n.EN['session_expired'], 'Your sign-in has expired. Please sign in again.')
        self.assertEqual(i18n.ZH['credits_relogin'], '登录已过期，请重新登录')
        self.assertEqual(i18n.ZH['credits_relogin_neutral'], '登录已过期，请重新登录')

    def test_free_chat_402_is_quiet(self):
        # Billing rejections on the free text model never leak upstream detail into the chat.
        raw = 'HTTP 402: insufficient_user_quota pre-consume FAKE_FIXTURE_ONLY'
        for exc in (raw, RuntimeError(raw), TaskError(raw, 'QUOTA')):
            self.assertEqual(error_actions.recovery_kind(exc), 'QUOTA')
            msg = error_actions.user_message(exc)
            self.assertEqual(msg, i18n.t('quota_continue'))
            for leak in ('402', 'insufficient_user_quota', 'pre-consume', 'FAKE_FIXTURE_ONLY'):
                self.assertNotIn(leak, msg)
        # Non-billing errors keep their original text.
        self.assertEqual(error_actions.user_message('network down'), 'network down')

    def test_user_message_hides_raw_bodies(self):
        forbidden = ('invalid api key', 'HTTP 401', 'HTTP 402', 'Account → Advanced', '账号 → 高级')
        cases = {
            'QUOTA': ('HTTP 402', 'quota exhausted', 'low balance', '积分不足',
                      TaskError('HTTP 402: quota exhausted', 'QUOTA')),
            'AUTH': ('HTTP 401', 'invalid API key', 'token expired',
                     TaskError('HTTP 401: invalid api key', 'AUTH')),
        }
        i18n.set_language('zh') if hasattr(i18n, 'set_language') else None
        # default language is whatever the module loaded; assert via keys by temporarily
        # checking the helper returns the current translation, never the raw body.
        for kind, details in cases.items():
            for detail in details:
                text = error_actions.user_message(detail)
                self.assertEqual(error_actions.recovery_kind(detail), kind)
                self.assertEqual(text, i18n.t('quota_continue' if kind == 'QUOTA' else 'session_expired'))
                low = text.lower()
                for raw in forbidden:
                    self.assertNotIn(raw.lower(), low)
        self.assertEqual(error_actions.user_message('HTTP 500 boom'), 'HTTP 500 boom')

    def test_actions_and_widget(self):
        if not _has_tk():
            self.skipTest('tkinter is not installed')
        for detail in ('HTTP 402', 'quota exhausted', 'low balance', '积分不足',
                       TaskError('fake', 'QUOTA'), 'HTTP 401', 'invalid API key',
                       'token expired', TaskError('fake', 'AUTH')):
            app, widget = Mock(), Mock()
            with patch('tkinter.ttk.Button') as button:
                error_actions.append_action(widget, app, detail)
                button.call_args.kwargs['command']()
                if error_actions.recovery_kind(detail) == 'QUOTA':
                    app.open_billing.assert_called_once_with('model_error')
                    app.start_oauth_login.assert_not_called()
                else:
                    app.start_oauth_login.assert_called_once_with(source='model_error')
                    app.open_billing.assert_not_called()
                widget.window_create.assert_called_once()
        self.assertIsNone(error_actions.action(Mock(), 'HTTP 500'))

    def test_text_response_classification(self):
        import storyboard
        for code, body, kind in ((402, {}, 'QUOTA'), (401, {}, 'AUTH'),
                                 (400, {'error': 'quota exhausted'}, 'QUOTA')):
            with patch('storyboard.api', return_value=(code, body)):
                with self.assertRaises(TaskError) as caught:
                    storyboard.chat_completions('fake', [])
                self.assertEqual(caught.exception.kind, kind)
                self.assertEqual(
                    error_actions.user_message(caught.exception),
                    i18n.t('quota_continue' if kind == 'QUOTA' else 'session_expired'),
                )

    def test_chat_and_ai_plan_handler(self):
        if not _has_tk():
            self.skipTest('tkinter is not installed')
        from chat_ui import ChatTab
        for kind in ('AUTH', 'QUOTA'):
            host = Mock()
            host.thread = Mock()
            host.app = Mock()
            host.status_var = Mock()
            with patch('error_actions.append_action') as append:
                ChatTab._on_error(host, TaskError('HTTP 401: invalid api key' if kind == 'AUTH' else 'HTTP 402: quota', kind))
                self.assertEqual(append.call_args.args[2].kind, kind)
                message = host._append_bubble.call_args.args[1]
                self.assertEqual(message, i18n.t('session_expired' if kind == 'AUTH' else 'quota_continue'))
                self.assertNotIn('invalid api key', message.lower())
                self.assertNotIn('HTTP 401', message)
                self.assertNotIn('HTTP 402', message)

    def test_batch_detail_handler(self):
        if not _has_tk():
            self.skipTest('tkinter is not installed')
        from batch_ui import BatchTab
        host = Mock()
        host.tree.selection.return_value = ['fake']
        host.detail = Mock()
        host.app = Mock()
        for kind in ('AUTH', 'QUOTA'):
            host.jobs = {'fake': dict(sheet='fake', row=1, note='HTTP 401: invalid api key' if kind == 'AUTH' else 'HTTP 402: quota exhausted',
                                      output='fake', prompt='fake', error_kind=kind)}
            with patch('error_actions.append_action') as append:
                BatchTab.show_detail(host)
                self.assertEqual(append.call_args.args[2], kind)
                written = host.detail.insert.call_args.args[1]
                self.assertIn(i18n.t('session_expired' if kind == 'AUTH' else 'quota_continue'), written)
                self.assertNotIn('invalid api key', written.lower())
