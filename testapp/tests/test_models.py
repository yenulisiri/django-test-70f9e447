from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from decimal import Decimal

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            input1=Decimal('5.0000000000'),
            input2=Decimal('3.0000000000'),
            operation='+',
            user=self.user
        )
        self.assertEqual(Calculation.objects.count(), 1)
        self.assertEqual(calculation.input1, Decimal('5.0000000000'))
        self.assertEqual(calculation.user, self.user)

    def test_model_validation(self):
        with self.assertRaises(ValidationError):
            calculation = Calculation(
                input1=Decimal('5.0000000000'),
                input2=Decimal('3.0000000000'),
                operation='invalid'
            )
            calculation.full_clean()

    def test_model_methods(self):
        calculation_add = Calculation.objects.create(
            input1=Decimal('5.0000000000'),
            input2=Decimal('3.0000000000'),
            operation='+',
            user=self.user
        )
        calculation_add.calculate()
        calculation_add.save()
        self.assertEqual(calculation_add.result, Decimal('8.0000000000'))
        self.assertIsNone(calculation_add.error)

        calculation_div_zero = Calculation.objects.create(
            input1=Decimal('9.0000000000'),
            input2=Decimal('0.0000000000'),
            operation='/',
            user=self.user
        )
        calculation_div_zero.calculate()
        calculation_div_zero.save()
        self.assertIsNone(calculation_div_zero.result)
        self.assertEqual(calculation_div_zero.error, "Division by zero")