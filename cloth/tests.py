from django.test import TestCase
from .models import Buyer, Cloth, CommentCloth


class BuyerListTests(TestCase):
    def test_buyer_list_displays_purchased_cloth(self):
        buyer = Buyer.objects.create(name='Test buyer')
        cloth = Cloth.objects.create(name='Test jacket')
        buyer.purchase.add(cloth)

        response = self.client.get('/buyer_list/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test jacket')


class ClothCommentAuthTests(TestCase):
    def setUp(self):
        self.cloth = Cloth.objects.create(name='Test jacket')

    def test_guest_sees_login_prompt_instead_of_comment_form(self):
        response = self.client.get('/cloth_list/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Чтобы оставить комментарий')
        self.assertNotContains(response, 'name="comment"')

    def test_guest_cannot_submit_comment(self):
        response = self.client.post('/cloth_list/', {
            'cloth_id': self.cloth.pk,
            'comment': 'Guest comment',
            'mark': 5,
        })

        self.assertRedirects(response, '/login/?next=/cloth_list/', fetch_redirect_response=False)
        self.assertFalse(CommentCloth.objects.exists())

    def test_authenticated_user_can_submit_comment(self):
        from django.contrib.auth import get_user_model

        user = get_user_model().objects.create_user(username='commenter', password='test-password')
        self.client.force_login(user)
        page = self.client.get('/cloth_list/')

        self.assertContains(page, 'name="comment"')

        response = self.client.post('/cloth_list/', {
            'cloth_id': self.cloth.pk,
            'comment': 'Member comment',
            'mark': 5,
        })

        self.assertRedirects(response, '/cloth_list/')
        self.assertEqual(CommentCloth.objects.get().comment, 'Member comment')

    def test_login_returns_to_requested_page(self):
        from django.contrib.auth import get_user_model

        get_user_model().objects.create_user(username='commenter', password='test-password')

        response = self.client.post('/login/?next=/cloth_list/', {
            'username': 'commenter',
            'password': 'test-password',
        })

        self.assertRedirects(response, '/cloth_list/')
