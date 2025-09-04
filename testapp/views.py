from rest_framework import generics, permissions
from .models import Calculation
from .serializers import CalculationSerializer
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated

class CalculationListCreate(generics.ListCreateAPIView):
    queryset = Calculation.objects.all()
    serializer_class = CalculationSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CalculationRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = Calculation.objects.all()
    serializer_class = CalculationSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_update(self, serializer):
        serializer.save()