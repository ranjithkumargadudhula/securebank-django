from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegistrationForm, UserLoginForm, AccountCreationForm
from .models import Account
from transactions.models import Transaction

def register_view(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Create default savings account
            Account.objects.create(user=user, account_type='savings', balance=1000.00)
            messages.success(request, 'Account created successfully! Please login.')
            return redirect('accounts:login')
    else:
        form = UserRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=email, password=password)
            if user is not None:
                login(request, user)
                return redirect('accounts:dashboard')
    else:
        form = UserLoginForm()
    return render(request, 'accounts/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('accounts:login')

@login_required
def dashboard_view(request):
    accounts = Account.objects.filter(user=request.user)
    recent_transactions = Transaction.objects.filter(
        sender_account__user=request.user
    ).order_by('-transaction_date')[:5] | Transaction.objects.filter(
        receiver_account__user=request.user
    ).order_by('-transaction_date')[:5]
    
    recent_transactions = recent_transactions.order_by('-transaction_date')[:5]
    
    context = {
        'accounts': accounts,
        'recent_transactions': recent_transactions,
    }
    return render(request, 'accounts/dashboard.html', context)

@login_required
def create_account_view(request):
    if request.method == 'POST':
        form = AccountCreationForm(request.POST)
        if form.is_valid():
            account = form.save(commit=False)
            account.user = request.user
            account.balance = 0.00
            account.save()
            messages.success(request, f'New account created! Account Number: {account.account_number}')
            return redirect('accounts:dashboard')
    else:
        form = AccountCreationForm()
    return render(request, 'accounts/create_account.html', {'form': form})
