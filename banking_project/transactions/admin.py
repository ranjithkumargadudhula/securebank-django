# transactions/admin.py
from django.contrib import admin
from .models import Transaction, TransactionLog

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['reference_number', 'transaction_type', 'amount', 'status', 'transaction_date']
    list_filter = ['transaction_type', 'status', 'transaction_date']
    search_fields = ['reference_number', 'sender_account__account_number', 'receiver_account__account_number']
    readonly_fields = ['transaction_id', 'reference_number']

@admin.register(TransactionLog)
class TransactionLogAdmin(admin.ModelAdmin):
    list_display = ['transaction', 'old_sender_balance', 'new_sender_balance', 'timestamp']
    list_filter = ['timestamp']