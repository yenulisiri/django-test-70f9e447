from django.urls import path
from . import views

urlpatterns = [
    path('calculations/', views.CalculationListCreate.as_view(), name='calculation-list-create'),
    path('calculations/<int:pk>/', views.CalculationRetrieveUpdateDestroy.as_view(), name='calculation-retrieve-update-destroy'),
]