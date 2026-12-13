from django.test import TestCase
from .models import Buyer, Cloth


class BuyerListTests(TestCase):
    def test_buyer_list_displays_purchased_cloth(self):
        buyer = Buyer.objects.create(name='Test buyer')
        cloth = Cloth.objects.create(name='Test jacket')
        buyer.purchase.add(cloth)

        response = self.client.get('/buyer_list/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test jacket')
