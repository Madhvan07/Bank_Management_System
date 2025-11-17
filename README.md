# Bank Management System

A comprehensive command-line based Bank Management System built with Python and MySQL. This system provides complete banking operations including account management, loan services, and Fastag functionality.

## Features

### 🔐 User Management
- **User Registration**: Create new bank accounts with validation
  - Username auto-generation based on name and birth year
  - Strong password validation (8+ chars, uppercase, lowercase, digit, special character)
  - Email and phone number validation
  - Date of birth validation
- **User Login**: Secure authentication system
- **Account Types**: Support for Savings and Current accounts

### 💰 Account Operations
- **Check Balance**: View account balance with formatted display
- **Deposit**: Add funds to account
- **Withdraw**: Withdraw funds with balance validation
- **Transfer Money**: Transfer funds between accounts with verification
- **Transaction History**: View complete transaction history with color-coded display
  - Exports transaction history to `transaction_history.txt`
  - Color-coded transactions (Green for deposits, Red for withdrawals)

### 💳 Loan Management
- **Loan Application**: Apply for various loan types:
  - Home Loan (7.5% interest)
  - Personal Loan (11.0% interest)
  - Auto Loan (9.0% interest)
  - Education Loan (5.5% interest)
  - Business Loan (10.0% interest)
  - Gold Loan (8.5% interest)
- **EMI Calculator**: Automatic EMI calculation with interest breakdown
- **Loan Statement**: Generate detailed loan statements with:
  - Monthly EMI breakdown
  - Principal and interest components
  - Remaining balance for each installment
  - Exports to `loan_statement_of{customer_id}.txt`
- **EMI Payment**: Pay loan installments
- **Loan History**: View all past and active loans
- **Active Loan Tracking**: Prevents multiple active loans

### 🚗 Fastag Services
- **Fastag Application**: Register for Fastag with vehicle number validation
- **Balance Check**: View Fastag wallet balance
- **Recharge**: Add funds to Fastag wallet from bank account
- **Toll Simulation**: Simulate toll plaza transactions across 10 different locations
- **Transaction History**: View Fastag usage history

### 🔔 Notifications
- Real-time notifications for all transactions
- Deposit/withdrawal notifications
- Loan-related notifications
- Transfer notifications
- Unread notification tracking

## Prerequisites

Before running this project, ensure you have the following installed:

- **Python 3.7+**
- **MySQL Server** (8.0 or higher recommended)
- **MySQL Connector for Python**

## Installation

1. **Clone the repository** (or download the project files)

2. **Install required Python packages**:
```bash
pip install mysql-connector-python tabulate colorama
```

3. **Set up MySQL Database**:
   - Create a MySQL database named `bank_management`
   - Update database credentials in `Project.py` (lines 11-16):
   ```python
   conn = mysql.connector.connect(
       host="localhost",
       user="YOUR_USERNAME",
       password="YOUR_PASSWORD",
       database="bank_management"
   )
   ```

4. **Create Database Tables**:
   The system requires the following tables:
   - `customers` - Stores customer information
   - `accounts` - Stores account details
   - `transactions` - Stores transaction history
   - `loans` - Stores loan information
   - `loan_repayments` - Tracks loan payments
   - `fasttags` - Stores Fastag information
   - `fasttag_usage` - Tracks Fastag transactions
   - `notifications` - Stores user notifications

   You can create these tables using the SQL schema (refer to `test.py` for example table structures).

## Usage

1. **Run the application**:
```bash
python Project.py
```

2. **Main Menu Options**:
   - **Register**: Create a new bank account
   - **Login**: Access your account
   - **Exit**: Close the application

3. **After Login**:
   - **Account Related Services**: Manage deposits, withdrawals, transfers, and view history
   - **Loan Related Services**: Apply for loans, pay EMI, view loan history
   - **Fastag Related Services**: Manage Fastag account and transactions
   - **Logout**: Return to main menu

## Project Structure

```
IP-SEM-3/
├── Project.py                    # Main application file
├── test.py                       # Test/utility scripts
├── transaction_history.txt       # Generated transaction history
├── loan_statement_of2025002.txt  # Generated loan statement
└── README.md                     # This file
```

## Key Classes

- **`User`**: Handles user registration, login, and notification management
- **`Bank`**: Core banking operations (deposit, withdraw, transfer, balance check)
- **`Loan`**: Loan application, EMI calculation, and payment processing
- **`Fastag`**: Fastag registration, recharge, and toll transaction simulation
- **`Main_class`**: Main application flow and menu navigation

## Technologies Used

- **Python 3**: Core programming language
- **MySQL**: Database management
- **mysql-connector-python**: MySQL database connectivity
- **tabulate**: Formatted table display
- **colorama**: Colored terminal output
- **tkinter**: GUI dialogs for loan statements
- **datetime**: Date and time handling
- **re**: Regular expressions for validation

## Features in Detail

### Password Validation
- Minimum 8 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one digit
- At least one special character

### Account Validation
- Initial balance must be greater than ₹5,000
- Phone number must be exactly 10 digits
- Email validation using regex
- Date of birth validation (must be in the past)

### Transaction Features
- All transactions are logged with timestamps
- Balance validation before withdrawals
- Transfer verification with receiver details
- Color-coded transaction display
- Export functionality for transaction history

### Loan Features
- EMI calculation using standard formula
- Multiple loan types with different interest rates
- Tenure options: 12, 24, 36, 48, 60, 72 months
- Loan statement generation with monthly breakdown
- Automatic loan status update on full payment

### Fastag Features
- Vehicle number validation (Indian format)
- Unique Fastag ID generation
- Toll plaza simulation with 10 different locations
- Balance tracking and history

## Notes

- The application uses a command-line interface
- All monetary values are displayed in Indian Rupees (₹)
- Transaction history and loan statements are automatically saved to text files
- The system prevents multiple active loans per customer
- All sensitive operations include validation and error handling

## Future Enhancements

- Web-based interface
- Mobile application
- Email notifications
- SMS alerts
- Credit card management
- Investment services
- Bill payment integration
- Multi-currency support

## License

This project is created for educational purposes as part of Semester III coursework.

## Author

Developed as part of IP-SEM-3 project.

---

**Note**: Remember to keep your database credentials secure and never commit them to version control. Consider using environment variables or configuration files for production use.

