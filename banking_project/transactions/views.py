from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from decimal import Decimal
from .forms import TransferMoneyForm
from .models import Transaction, TransactionLog
from accounts.models import Account

@login_required
@transaction.atomic
def transfer_money_view(request):
    if request.method == 'POST':
        form = TransferMoneyForm(request.user, request.POST)
        if form.is_valid():
            from_account = form.cleaned_data['from_account']
            receiver_account_number = form.cleaned_data['receiver_account_number']
            amount = form.cleaned_data['amount']
            description = form.cleaned_data['description']
            
            try:
                # Lock accounts to prevent race conditions
                sender = Account.objects.select_for_update().get(id=from_account.id)
                receiver = Account.objects.select_for_update().get(account_number=receiver_account_number)
                
                # Validation
                if sender.account_number == receiver.account_number:
                    messages.error(request, 'Cannot transfer to the same account!')
                    return redirect('transactions:transfer')
                
                if sender.balance < amount:
                    messages.error(request, 'Insufficient balance!')
                    return redirect('transactions:transfer')
                
                if amount <= 0:
                    messages.error(request, 'Amount must be greater than zero!')
                    return redirect('transactions:transfer')
                
                # Store old balances
                old_sender_balance = sender.balance
                old_receiver_balance = receiver.balance
                
                # Perform transaction
                sender.balance -= amount
                receiver.balance += amount
                
                sender.save()
                receiver.save()
                
                # Create transaction record
                txn = Transaction.objects.create(
                    sender_account=sender,
                    receiver_account=receiver,
                    transaction_type='transfer',
                    amount=amount,
                    status='completed',
                    description=description
                )
                
                # Create transaction log
                TransactionLog.objects.create(
                    transaction=txn,
                    old_sender_balance=old_sender_balance,
                    new_sender_balance=sender.balance,
                    old_receiver_balance=old_receiver_balance,
                    new_receiver_balance=receiver.balance
                )
                
                messages.success(request, f'Transfer successful! Reference: {txn.reference_number}')
                return redirect('accounts:dashboard')
                
            except Account.DoesNotExist:
                messages.error(request, 'Receiver account not found!')
                return redirect('transactions:transfer')
            except Exception as e:
                messages.error(request, f'Transaction failed: {str(e)}')
                return redirect('transactions:transfer')
    else:
        form = TransferMoneyForm(request.user)
    
    return render(request, 'transactions/transfer.html', {'form': form})

@login_required
def transaction_history_view(request):
    user_accounts = Account.objects.filter(user=request.user)
    
    sent_transactions = Transaction.objects.filter(sender_account__in=user_accounts)
    received_transactions = Transaction.objects.filter(receiver_account__in=user_accounts)
    
    all_transactions = (sent_transactions | received_transactions).distinct().order_by('-transaction_date')
    
    context = {
        'transactions': all_transactions,
    }
    return render(request, 'transactions/history.html', context)

@login_required
def deposit_view(request):
    if request.method == 'POST':
        account_id = request.POST.get('account_id')
        amount = Decimal(request.POST.get('amount'))
        
        with transaction.atomic():
            account = Account.objects.select_for_update().get(id=account_id, user=request.user)
            old_balance = account.balance
            account.balance += amount
            account.save()
            
            txn = Transaction.objects.create(
                receiver_account=account,
                transaction_type='deposit',
                amount=amount,
                status='completed',
                description='Cash Deposit'
            )
            
            TransactionLog.objects.create(
                transaction=txn,
                old_receiver_balance=old_balance,
                new_receiver_balance=account.balance
            )
            
            messages.success(request, f'Deposit successful! Reference: {txn.reference_number}')
    
    accounts = Account.objects.filter(user=request.user, status='active')
    return render(request, 'transactions/deposit.html', {'accounts': accounts})
