from django.contrib import admin
from django.urls import path, include
from sandbox import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('token/', views.obtain_auth_token, name='obtain_token'),
    path('status/', views.status, name='status'),
    path('customers/', include('sandbox.urls')),
    path('payments/', include('stripe_payments.urls')),
]


