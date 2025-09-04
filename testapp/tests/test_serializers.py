from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer
from decimal import Decimal

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        
    def test_serializer_valid_data(self):
        data = {
            'input1': '5.0000000000',
            'input2': '3.0000000000',
            'operation': '+',
            'user': self.user.pk
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()

        self.assertEqual(calculation.input1, Decimal('5.0000000000'))
        self.assertEqual(calculation.input2, Decimal('3.0000000000'))
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.result, Decimal('8.0000000000'))
        self.assertIsNone(calculation.error)

    def test_serializer_invalid_data(self):
        data = {
            'input1': '5.0000000000',
            'input2': '0.0000000000',
            'operation': '/',
            'user': self.user.pk
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertIsNone(calculation.result)
        self.assertEqual(calculation.error, "Division by zero")
    
    def test_serializer_update(self):
        calculation = Calculation.objects.create(
            input1=Decimal('5.0000000000'),
            input2=Decimal('3.0000000000'),
            operation='+',
            user=self.user,
            result=Decimal('8.0000000000')
        )

        data = {
            'input1': '10.0000000000',
            'input2': '4.0000000000',
            'operation': '-',
            'user': self.user.pk
        }

        serializer = CalculationSerializer(calculation, data=data)

        self.assertTrue(serializer.is_valid())
        updated_calculation = serializer.save()
        self.assertEqual(updated_calculation.input1, Decimal('10.0000000000'))
        self.assertEqual(updated_calculation.input2, Decimal('4.0000000000'))
        self.assertEqual(updated_calculation.operation, '-')
        self.assertEqual(updated_calculation.result, Decimal('6.0000000000'))