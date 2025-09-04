from rest_framework import serializers
from .models import Calculation
from django.contrib.auth.models import User

class CalculationSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), required=False, allow_null=True)
    class Meta:
        model = Calculation
        fields = ['id', 'input1', 'input2', 'operation', 'result', 'error', 'timestamp', 'user']
        read_only_fields = ['id', 'result', 'error', 'timestamp']

    def create(self, validated_data):
        calculation = Calculation(**validated_data)
        if calculation.calculate():
            calculation.save()
        else:
            pass # Error will be saved in the model

        return calculation

    def update(self, instance, validated_data):
        instance.input1 = validated_data.get('input1', instance.input1)
        instance.input2 = validated_data.get('input2', instance.input2)
        instance.operation = validated_data.get('operation', instance.operation)

        if instance.calculate():
            instance.save()
        else:
             pass # Error will be saved in the model

        return instance