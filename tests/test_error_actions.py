import unittest
from unittest.mock import Mock, patch
import error_actions
from wan_core import TaskError
import i18n
import storyboard


class RecoveryTests(unittest.TestCase):
    def test_all_locales(self):
        for pack in (i18n.ZH, i18n.EN, i18n.ES, i18n.PT):
            for key in ('topup_btn', 'relogin_btn'):
                self.assertTrue(pack[key])

    def test_actions_and_widget(self):
        for detail in ('HTTP 402', 'quota exhausted', 'low balance', '积分不足',
                       TaskError('fake', 'QUOTA'), 'HTTP 401', 'invalid API key',
                       'token expired', TaskError('fake', 'AUTH')):
            app, widget = Mock(), Mock()
            with patch('error_actions.ttk.Button') as button:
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
        for code, body, kind in ((402, {}, 'QUOTA'), (401, {}, 'AUTH'),
                                 (400, {'error': 'quota exhausted'}, 'QUOTA')):
            with patch('storyboard.api', return_value=(code, body)):
                with self.assertRaises(TaskError) as caught:
                    storyboard.chat_completions('fake', [])
                self.assertEqual(caught.exception.kind, kind)

    def test_chat_and_ai_plan_handler(self):
        from chat_ui import ChatTab
        for kind in ('AUTH', 'QUOTA'):
            host = Mock()
            with patch('error_actions.append_action') as append:
                ChatTab._on_error(host, TaskError('fake', kind))
                self.assertEqual(append.call_args.args[2].kind, kind)

    def test_batch_detail_handler(self):
        from batch_ui import BatchTab
        host = Mock()
        host.tree.selection.return_value = ['fake']
        for kind in ('AUTH', 'QUOTA'):
            host.jobs = {'fake': dict(sheet='fake', row=1, note='fake', output='fake',
                                      prompt='fake', error_kind=kind)}
            with patch('error_actions.append_action') as append:
                BatchTab.show_detail(host)
                self.assertIn(kind, append.call_args.args[2])
