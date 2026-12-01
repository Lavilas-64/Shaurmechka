from django.urls import path
from django.views.generic import TemplateView
from . import views

app_name = 'orders'

urlpatterns = [
    # ... ваши существующие пути (например, checkout) ...
    path('checkout/', views.CheckoutView.as_view(), name='checkout'),

    # ДОБАВЛЯЕТЕ ЭТИ ДВЕ СТРОКИ:
    path('payment/webhook/', views.yookassa_webhook, name='yookassa_webhook'),
    path('payment/success/', TemplateView.as_view(template_name='orders/payment_success.html'), name='payment_success'),
]