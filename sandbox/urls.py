from django.urls import path
from . import views

urlpatterns = [
    path('', views.Customers.as_view(), name='customers'),
    path("<int:pk>/", views.Customers.as_view(), name='customer_detail'),
]