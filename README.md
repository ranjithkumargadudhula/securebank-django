# SecureBank 🏦  
A secure, full-stack banking web application built using Django.

## 📌 Overview
SecureBank is a role-based banking application that allows users to securely manage bank accounts, perform transactions, and view transaction history.  
The project focuses on **security, data consistency, and real-world banking workflows**.

---

## 🚀 Features

### 👤 User Management
- Custom user model with **email-based authentication**
- User registration, login, and logout
- Secure password hashing and validation
- Role-based access using Django authentication

### 🏦 Account Management
- Multiple bank accounts per user
- Auto-generated **unique 16-digit account numbers**
- Account status handling (Active / Frozen / Closed)
- Real-time balance updates

### 💸 Transactions
- Secure **deposit** and **fund transfer**
- Atomic transactions using `transaction.atomic()`
- Race-condition safe operations using `select_for_update()`
- Unique transaction reference numbers

### 📜 Transaction History & Audit
- Complete transaction history per user
- Debit / Credit indication
- Transaction logging with **before & after balance tracking**
- Status tracking (Pending / Completed / Failed)

### 🔐 Security
- CSRF protection
- Secure session handling
- POST-based logout
- Server-side validation for all financial operations

---

## 🛠️ Tech Stack
- **Backend:** Python, Django
- **Frontend:** HTML, Bootstrap 5, Font Awesome
- **Database:** SQLite (Development), PostgreSQL (Production-ready)
- **Authentication:** Django Custom User Model
- **Others:** Django Messages Framework, Crispy Forms

---

## 📂 Project Structure

SecureBank/
│
├── accounts/ # User & account management
├── transactions/ # Deposit, transfer, transaction history
├── templates/ # HTML templates
├── static/ # CSS, JS, images
├── banking_project/ # Project settings & URLs
└── manage.py



---

## ⚙️ Setup Instructions

1. Clone the repository  
   ```bash
   git clone https://github.com/ranjithkumargadudhula/securebank-django.git
   cd securebank-django
2. Create and activate virtual environment

python -m venv venv
source venv/bin/activate     # Windows: venv\Scripts\activate

3. Install dependencies

pip install -r requirements.txt


4. Run migrations

python manage.py makemigrations
python manage.py migrate


5. Create superuser

python manage.py createsuperuser


6. Start the server

python manage.py runserver


7. Open in browser

http://127.0.0.1:8000/
