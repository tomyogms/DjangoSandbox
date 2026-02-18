from django.urls import path
from . import views

urlpatterns = [
    path("api/v1/payments/", views.StripePaymentView.as_view(), name="stripe_payment"),
    path("api/v1/payments/<str:id>/", views.StripePaymentView.as_view(), name="stripe_payment_detail")
]


