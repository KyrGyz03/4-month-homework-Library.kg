from django.test import TestCase
from django.contrib.auth.models import User


class ProfileViewTests(TestCase):
    def test_profile_loads_for_user_without_custom_profile(self):
        user = User.objects.create_user(username='plain_user', password='test-password')
        self.client.force_login(user)

        response = self.client.get('/profile/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'plain_user')
        self.assertContains(response, 'Фото профиля не добавлено')
