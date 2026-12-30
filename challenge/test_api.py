from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from unittest.mock import patch


class ChallengeAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user('annisa', password='pw12345')
        self.other = User.objects.create_user('lain', password='pw12345')

    def test_daily_quests(self):
        self.client.force_authenticate(self.user)
        res = self.client.get('/api/challenge/daily/')
        self.assertEqual(res.status_code, 200)
        self.assertIn('quests', res.data)

    def test_claiming_a_quest_requires_authentication(self):
        res = self.client.post('/api/challenge/daily/not-a-real-quest/claim/')
        self.assertIn(res.status_code, (401, 403))

    def test_unknown_quest_cannot_be_claimed_for_xp(self):
        self.client.force_authenticate(self.user)
        res = self.client.post('/api/challenge/daily/not-a-real-quest/claim/')
        self.assertEqual(res.status_code, 404)

    @patch('challenge.api_views.todays_quests', side_effect=RuntimeError('database unavailable'))
    def test_daily_endpoint_does_not_return_fake_quests_when_data_fails(self, _mock_quests):
        self.client.force_authenticate(self.user)
        res = self.client.get('/api/challenge/daily/')
        self.assertEqual(res.status_code, 503)
        self.assertFalse(res.data['status'])
