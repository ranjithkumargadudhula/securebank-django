from django.urls import path
from . import views

app_name = 'transactions'

urlpatterns = [
    path('transfer/', views.transfer_money_view, name='transfer'),
    path('history/', views.transaction_history_view, name='history'),
    path('deposit/', views.deposit_view, name='deposit'),
]
