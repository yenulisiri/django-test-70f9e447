from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
from decimal import Decimal

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        self.list_url = reverse('calculation-list-create')

    def test_get_endpoint(self):
        Calculation.objects.create(input1=Decimal('5.0000000000'), input2=Decimal('3.0000000000'), operation='+', result=Decimal('8.0000000000'), user=self.user)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_post_endpoint_success(self):
        data = {
            'input1': '5.0000000000',
            'input2': '3.0000000000',
            'operation': '+'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, Decimal('8.0000000000'))
        self.assertEqual(calculation.user, self.user)

    def test_post_endpoint_division_by_zero(self):
        data = {
            'input1': '9.0000000000',
            'input2': '0.0000000000',
            'operation': '/'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertIsNone(calculation.result)
        self.assertEqual(calculation.error, "Division by zero")