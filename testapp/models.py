from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.models import User

class Calculation(models.Model):
    input1 = models.DecimalField(max_digits=19, decimal_places=10)
    input2 = models.DecimalField(max_digits=19, decimal_places=10)
    operation = models.CharField(
        max_length=1,
        choices=[
            ('+', '+'),
            ('-', '-'),
            ('*', '*'),
            ('/', '/')
        ]
    )
    result = models.DecimalField(max_digits=19, decimal_places=10, blank=True, null=True)
    error = models.TextField(blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='calculations', null=True, blank=True)

    def __str__(self):
        return f'{self.input1} {self.operation} {self.input2} = {self.result}'

    def calculate(self):
        try:
            if self.operation == '+':
                self.result = self.input1 + self.input2
            elif self.operation == '-':
                self.result = self.input1 - self.input2
            elif self.operation == '*':
                self.result = self.input1 * self.input2
            elif self.operation == '/':
                if self.input2 == 0:
                    raise ZeroDivisionError("Division by zero")
                self.result = self.input1 / self.input2
            else:
                self.error = "Invalid operation"
                return False
            self.error = None
            return True
        except ZeroDivisionError as e:
            self.error = str(e)
            self.result = None
            return False
        except Exception as e:
            self.error = str(e)
            self.result = None
            return False