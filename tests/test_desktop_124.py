"""Tests for Desktop 1.24 preview: first-clip trial, insufficient top-up,
signed-out pending balance, new models & Kling 4.5 Preview, UTM, and analytics."""
import json
import tempfile
import unittest
import urllib.parse
from pathlib import Path
from unittest.mock import Mock, patch

import analytics
import app
import conversation_store as store
import i18n
import models
import payment_ui
import utm_attr
import wan_core
from tests.test_app_flow import Value


class _FakePrompt:
    def __init__(self, text=''):
        self.text = text

    def get(self, *_args):
        return self.text

    def delete(self, *_args):
        self.text = ''

    def insert(self, _index, value):
        self.text = value


class _FakeCombo:
    def __init__(self, mid):
        self._mid = mid

    def current_id(self):
        return self._mid


def _make_host(credits=None, logged_in=True, model=models.DEFAULT_MODEL_ID,
               duration='5', resolution='720p', ratio='16:9'):
    host = app.App.__new__(app.App)
    host.busy = False
    host._params_source = 'default'
    host._programmatic_param_update = False
    host.oauth_session = {'access_token': 'tok', 'profile': {'credits': credits}} if logged_in else None
    host.model_id = Value(model)
    host.model_label = Value('')
    host._model_labels = {}
    host.duration = Value(str(duration))
    host.resolution = Value(resolution)
    host.ratio = Value(ratio)
    host.prompt = _FakePrompt('a cinematic shot')
    host.cost = Value('')
    host.generate_btn = Mock()
    host.credit_tip = Mock()
    host.credit_tip_title = Value('')
    host.credit_tip_text = Value('')
    host.credit_tip_suggest = Value('')
    host.credit_tip_button = Mock()
    host.refresh_promo = Mock()
    host._clear_ai_review = Mock()
    host._sync_model_widgets = Mock()
    host._refresh_model_combo = Mock()
    host.records = {}
    return host


class FirstClipTrialTests(unittest.TestCase):
    def setUp(self):
        i18n.set_language('zh')
        self.addCleanup(i18n.set_language, 'zh')

    def test_balance_tiers_and_default_switching(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(store, 'DATA_DIR', Path(tmp)):
            host = _make_host(credits=100)
            self.assertTrue(host.adapt_initial_budget())
            self.assertEqual(host.model_id.get(), 'wan3.0-video')
            self.assertEqual(str(host.duration.get()), '2')
            self.assertEqual(host.resolution.get(), '480p')
            self.assertEqual(host._params_source, 'default')

            # Balance rises >= 155 while still default -> back to Mini 5s 720p
            host.oauth_session['profile']['credits'] = 155
            self.assertTrue(host.adapt_initial_budget())
            self.assertEqual(host.model_id.get(), models.DEFAULT_MODEL_ID)
            self.assertEqual(str(host.duration.get()), '5')
            self.assertEqual(host.resolution.get(), '720p')
            self.assertEqual(host._params_source, 'default')

            # Back to 120 -> Wan 2s 480p
            host.oauth_session['profile']['credits'] = 120
            self.assertTrue(host.adapt_initial_budget())
            self.assertEqual(host.model_id.get(), 'wan3.0-video')

            # Drop below 100 -> keeps current params (Wan 2s 480p)
            host.oauth_session['profile']['credits'] = 40
            self.assertFalse(host.adapt_initial_budget())
            self.assertEqual(host.model_id.get(), 'wan3.0-video')
            self.assertEqual(str(host.duration.get()), '2')
            self.assertEqual(host.resolution.get(), '480p')

            # Unknown balance -> keeps current params
            host.oauth_session['profile']['credits'] = None
            self.assertFalse(host.adapt_initial_budget())
            self.assertEqual(host.model_id.get(), 'wan3.0-video')

    def test_user_chosen_params_never_overridden_and_reselect_is_not_user_choice(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(store, 'DATA_DIR', Path(tmp)):
            host = _make_host(credits=100)
            host.adapt_initial_budget()
            self.assertEqual(host.model_id.get(), 'wan3.0-video')
            self.assertEqual(host._params_source, 'default')

            # Re-selecting the already-selected model is NOT a user choice and fires no analytics
            host.model_combo = _FakeCombo('wan3.0-video')
            with patch.object(analytics, 'notify_model_card_select') as mock_select:
                host._on_model_picked()
                mock_select.assert_not_called()
            self.assertEqual(host._params_source, 'default')

            # Selecting a different model IS a user choice and fires model_card_select
            host.model_combo = _FakeCombo('happywan')
            with patch.object(analytics, 'notify_model_card_select') as mock_select:
                host._on_model_picked()
                mock_select.assert_called_once_with('happywan', source='dropdown')
            self.assertEqual(host._params_source, 'user')

            # Subsequent balance change must not override user choice
            host.oauth_session['profile']['credits'] = 500
            self.assertFalse(host.adapt_initial_budget())
            self.assertEqual(host.model_id.get(), 'happywan')

    def test_legacy_saved_form_detection(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(store, 'DATA_DIR', Path(tmp)):
            # Legacy form equal to initial default -> treated as 'default' -> adapts to trial at balance 100
            store.write('generate_form', {
                'prompt': '',
                'model': models.DEFAULT_MODEL_ID,
                'duration': '5',
                'resolution': '720p',
                'ratio': '16:9',
            })
            host = _make_host(credits=100)
            host._restore_generate_form()
            self.assertEqual(host._params_source, 'default')
            self.assertEqual(host.model_id.get(), 'wan3.0-video')

            # Legacy form with non-default ratio -> treated as 'user' -> never overridden
            store.write('generate_form', {
                'prompt': '',
                'model': models.DEFAULT_MODEL_ID,
                'duration': '5',
                'resolution': '720p',
                'ratio': '9:16',
            })
            host2 = _make_host(credits=100)
            host2._restore_generate_form()
            self.assertEqual(host2._params_source, 'user')
            self.assertEqual(host2.model_id.get(), models.DEFAULT_MODEL_ID)
            self.assertEqual(host2.ratio.get(), '9:16')

    def test_retain_completed_trial_only_for_submitted_trial_ids(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(store, 'DATA_DIR', Path(tmp)):
            host = _make_host(credits=200)
            # Older Wan 2s 480p record NOT in trial_submits must not rewrite form
            old_rec = {
                'local_id': 'old_rec_1',
                'state': '已完成',
                'model': 'wan3.0-video',
                'duration': 2,
                'resolution': '480p',
                'ratio': '16:9',
            }
            self.assertFalse(host.retain_completed_trial(old_rec))
            self.assertEqual(host._params_source, 'default')

            # Record submitted as trial -> retained and locked to 'completed'
            host._record_trial_submit('trial_rec_1')
            trial_rec = dict(old_rec, local_id='trial_rec_1')
            self.assertTrue(host.retain_completed_trial(trial_rec))
            self.assertEqual(host._params_source, 'completed')
            self.assertEqual(host.model_id.get(), 'wan3.0-video')
            self.assertEqual(str(host.duration.get()), '2')
            self.assertEqual(host.resolution.get(), '480p')
            # High balance must not override 'completed'
            self.assertFalse(host.adapt_initial_budget())
            self.assertEqual(host.model_id.get(), 'wan3.0-video')


class InsufficientAndSignedOutTests(unittest.TestCase):
    def setUp(self):
        i18n.set_language('zh')
        self.addCleanup(i18n.set_language, 'zh')

    def test_insufficient_credits_keeps_generate_enabled_and_opens_topup(self):
        host = _make_host(credits=40, model='wan3.0-video', duration='2', resolution='480p')
        host.open_generate_topup = Mock()
        host.update_cost()
        host.generate_btn.configure.assert_called_with(state='normal')
        host.credit_tip.pack.assert_called()
        host.generate()
        host.open_generate_topup.assert_called_once_with((100, 40))

    def test_signed_out_shows_balance_pending_in_all_desktop_languages(self):
        expected = {
            'zh': '余额待确认',
            'en': 'Balance pending',
            'es': 'Saldo pendiente',
            'pt': 'Saldo pendente',
        }
        for lang, text in expected.items():
            i18n.set_language(lang)
            host = _make_host(logged_in=False)
            host.update_cost()
            self.assertEqual(host.cost.get(), text, lang)
            host.generate_btn.configure.assert_called_with(state='normal')


class NewModelsAndKling45Tests(unittest.TestCase):
    def setUp(self):
        i18n.set_language('zh')
        self.addCleanup(i18n.set_language, 'zh')

    def test_new_models_registered_ordered_and_priced(self):
        self.assertEqual(models.DEFAULT_MODEL_ID, 'dreamina-seedance-2-0-mini-260615')
        self.assertEqual(models.MODEL_ORDER[0], models.DEFAULT_MODEL_ID)
        for mid in (
            'happywan',
            'happywan-prime',
            'dreamina-seedance-2-6-261215',
            'dreamina-seedance-2-6-flash-261215',
            'kling-4.5-preview',
        ):
            self.assertIn(mid, models.MODELS)
            self.assertIn(mid, models.MODEL_ORDER)

        # Verified prices -> credits (USD * 1000)
        self.assertEqual(store.estimate_credits(models.estimate_cost(5, '720p', 'dreamina-seedance-2-6-261215')), 1265)
        self.assertEqual(store.estimate_credits(models.estimate_cost(5, '720p', 'dreamina-seedance-2-6-flash-261215')), 510)
        self.assertEqual(store.estimate_credits(models.estimate_cost(5, '480p', 'dreamina-seedance-2-6-flash-261215')), 255)
        self.assertEqual(store.estimate_credits(models.estimate_cost(5, '480p', 'kling-4.5-preview')), 330)
        self.assertEqual(store.estimate_credits(models.estimate_cost(5, '1080p', 'kling-4.5-preview')), 1230)
        self.assertEqual(store.estimate_credits(models.estimate_cost(5, '720p', 'happywan')), 500)
        self.assertEqual(store.estimate_credits(models.estimate_cost(5, '720p', 'happywan-prime')), 700)
        self.assertNotIn('720p', models.get_model('kling-4.5-preview').resolutions)

    def test_kling_45_720p_snap_and_translated_notice(self):
        spec = models.get_model('kling-4.5-preview')
        dur, res, ratio, changes = models.snap_params(spec, 5, '720p', '16:9')
        self.assertEqual((dur, res, ratio), (5, '480p', '16:9'))
        self.assertEqual(changes, [('resolution', '720p', '480p')])
        self.assertEqual(
            models.format_adjust_notice(spec, changes, lang='zh'),
            'Kling 4.5 Preview 不支持 720p，已改为 480p',
        )
        self.assertEqual(
            models.format_adjust_notice(spec, changes, lang='en'),
            'Kling 4.5 Preview does not support 720p; switched to 480p.',
        )
        self.assertEqual(
            models.format_adjust_notice(spec, changes, lang='es'),
            'Kling 4.5 Preview no admite 720p; cambiado a 480p.',
        )
        self.assertEqual(
            models.format_adjust_notice(spec, changes, lang='pt'),
            'Kling 4.5 Preview não suporta 720p; alterado para 480p.',
        )

    def test_kling_45_submit_poll_and_generation_analytics(self):
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = Path(tmp)
            out = data_dir / 'k45.mp4'
            events = []
            analytics.boot(data_dir=data_dir, app_version=wan_core.APP_VERSION,
                           transport=events.append, config={'project_key': 'phc_test', 'host': 'https://us.i.posthog.com'})
            analytics.set_consent(True)
            events.clear()

            request = wan_core.payload('a sunlit street', 5, '480p', '16:9', model='kling-4.5-preview')
            self.assertEqual(request['model_name'], 'kling-4.5-preview')
            self.assertEqual(request['settings'], {'resolution': '480p', 'aspect_ratio': '16:9', 'duration': 5})
            self.assertEqual(request['_submit_path'], '/kling/text-to-video')
            self.assertEqual(request['_poll_kind'], 'kling_v45')

            def fake_api(method, url, key, payload=None, timeout=30):
                if method == 'POST':
                    self.assertTrue(url.endswith('/kling/text-to-video'), url)
                    return 200, {'code': 0, 'data': {'id': 'k45_task_9', 'status': 'submitted'}}
                self.assertIn('/kling/tasks?task_ids=k45_task_9', url)
                return 200, {'code': 0, 'data': [{
                    'id': 'k45_task_9',
                    'status': 'succeeded',
                    'outputs': [{'type': 'video', 'url': 'https://cdn.example.com/k45.mp4'}],
                }]}

            def fake_download(key, url, dest, **_kw):
                Path(dest).write_bytes(b'\x00\x00\x00\x18ftypisom' + b'x' * 64)
                client.save(state='已完成', bytes=76, download_url='')
                return 'ok'

            client = wan_core.Client(data_dir=data_dir)
            with patch.object(wan_core, 'api', side_effect=fake_api), patch.object(client, 'try_download', side_effect=fake_download):
                rec = client.submit(['sk-test'], request, out)
            self.assertEqual(rec['model'], 'kling-4.5-preview')
            self.assertEqual(rec['poll_kind'], 'kling_v45')
            self.assertEqual(rec['duration'], 5)
            self.assertEqual(rec['resolution'], '480p')
            self.assertTrue(out.exists())

            analytics.get_client().flush()
            gen_starts = [e for e in events if e['event'] == 'generation_start']
            gen_succ = [e for e in events if e['event'] == 'generation_success']
            self.assertEqual(len(gen_starts), 1)
            self.assertEqual(gen_starts[0]['properties']['model'], 'kling-4.5-preview')
            self.assertEqual(gen_starts[0]['properties']['requested_duration_s'], 5)
            self.assertEqual(len(gen_succ), 1)
            self.assertEqual(gen_succ[0]['properties']['model'], 'kling-4.5-preview')
            analytics.reset_client()


class UtmAndAnalytics124Tests(unittest.TestCase):
    def setUp(self):
        i18n.set_language('zh')
        self.addCleanup(i18n.set_language, 'zh')

    def test_version_is_1_24_0(self):
        self.assertEqual(wan_core.APP_VERSION, '1.24.0')

    def test_topup_billing_utm_and_model_outbound_utm(self):
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = Path(tmp)
            with patch.object(utm_attr, 'DATA_DIR', data_dir):
                utm_attr.capture({'utm_source': 'google', 'utm_medium': 'cpc', 'utm_campaign': 'ads'}, data_dir=data_dir)
                for lang, path in (('zh', '/zh-Hans/billing'), ('en', '/billing'), ('es', '/billing'), ('pt', '/billing')):
                    i18n.set_language(lang)
                    url = app.billing_url(content=utm_attr.CONTENT_TOPUP_BILLING)
                    parts = urllib.parse.urlsplit(url)
                    self.assertEqual(parts.path, path)
                    q = dict(urllib.parse.parse_qsl(parts.query))
                    self.assertEqual(q['utm_source'], 'videostudio')
                    self.assertEqual(q['utm_medium'], 'app')
                    self.assertEqual(q['utm_campaign'], 'video-studio')
                    self.assertEqual(q['utm_content'], 'app.topup_billing')

        for spec in models.MODELS.values():
            for doc_u in (spec.docs_url, spec.docs_url_zh):
                q = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(doc_u).query))
                self.assertEqual(q.get('utm_source'), 'videostudio', spec.id)
                self.assertEqual(q.get('utm_medium'), 'app', spec.id)
                self.assertEqual(q.get('utm_content'), 'app.model_docs', spec.id)
            for price_u in (spec.model_page_url, spec.model_page_url_zh):
                q = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(price_u).query))
                self.assertEqual(q.get('utm_source'), 'videostudio', spec.id)
                self.assertEqual(q.get('utm_medium'), 'app', spec.id)
                self.assertEqual(q.get('utm_content'), 'app.model_price', spec.id)

    def test_new_analytics_events_sanitize_and_strip_pii(self):
        self.assertEqual(
            analytics.sanitize_properties('chat_entry_click', {'source': 'tab', 'token': 'secret'})['source'],
            'tab',
        )
        self.assertNotIn('token', analytics.sanitize_properties('chat_entry_click', {'source': 'tab', 'token': 'secret'}))
        self.assertEqual(
            analytics.sanitize_properties('payment_status_check', {'source': 'manual', 'package_id': '22', 'channel': 'limeng', 'order_no': 'ord_1'})['source'],
            'manual',
        )
        self.assertNotIn('order_no', analytics.sanitize_properties('payment_status_check', {'source': 'manual', 'order_no': 'ord_1'}))
        m_props = analytics.sanitize_properties('model_card_select', {'model': 'dreamina-seedance-2-6-261215', 'source': 'dropdown', 'email': 'a@b.com'})
        self.assertEqual(m_props['model'], 'dreamina-seedance-2-6-261215')
        self.assertEqual(m_props['source'], 'dropdown')
        self.assertNotIn('email', m_props)
        g_props = analytics.sanitize_properties('generation_start', {'model': 'wan3.0-video', 'source': 'first_clip_trial', 'surface': 'generate'})
        self.assertEqual(g_props['source'], 'first_clip_trial')

    def test_poll_checkout_emits_payment_status_check(self):
        with patch.object(payment_ui.payment, 'status', return_value=0),              patch.object(payment_ui.oauth_desktop, 'fetch_userinfo', return_value={'credits': 100}),              patch.object(analytics, 'notify_payment_status_check') as mock_check:
            payment_ui.poll_checkout('tok', 'ord-1', source='poll', package_id='22', channel='limeng')
            mock_check.assert_called_once_with(source='poll', package_id='22', channel='limeng')


if __name__ == '__main__':
    unittest.main()
