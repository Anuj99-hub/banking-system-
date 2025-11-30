# Banking System

A console-based banking application built with Python, demonstrating Object-Oriented Programming principles and containerized with Docker.

## Features

### Core Banking Operations
- **Account Creation**: Generate unique account numbers with secure password protection
- **Deposit**: Add funds to your account
- **Withdrawal**: Withdraw funds with balance validation
- **Fund Transfer**: Transfer money between accounts
- **Balance Inquiry**: Check current account balance
- **Transaction History**: View last 10 transactions with timestamps

### Security Features
- SHA-256 password hashing
- Secure authentication system
- Session-based login/logout
- Password strength validation (minimum 6 characters)

### Data Management
- JSON-based persistent storage
- Automatic data saving after each transaction
- Transaction history tracking
- Data recovery on application restart

## Project Structure

```
banking-system/
├── banking_system.py      # Main application
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose setup
├── README.md            # Documentation
└── data/                # Persistent data storage
    └── bank_data.json   # Account data (auto-generated)
```

## Requirements

- Python 3.11+
- Docker (optional, for containerization)
- Docker Compose (optional)

## Installation & Usage

### Option 1: Run with Python

1. **Clone or download the project**
   ```bash
   mkdir banking-system
   cd banking-system
   ```

2. **Run the application**
   ```bash
   python banking_system.py
   ```

### Option 2: Run with Docker

1. **Build and run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

2. **Run in interactive mode**
   ```bash
   docker-compose run --rm banking-system
   ```

3. **Stop the container**
   ```bash
   docker-compose down
   ```

### Option 3: Run with Docker directly

1. **Build the image**
   ```bash
   docker build -t banking-system .
   ```

2. **Run the container**
   ```bash
   docker run -it --rm -v $(pwd)/data:/app/data banking-system
   ```

## Usage Guide

### Creating an Account
1. Select option `1` from the main menu
2. Enter your name
3. Create a password (minimum 6 characters)
4. Save your account number for future logins

### Logging In
1. Select option `2` from the main menu
2. Enter your account number (format: ACC000001)
3. Enter your password

### Performing Transactions
Once logged in, you can:
- **Check Balance** - View current account balance
- **Deposit** - Add money to your account
- **Withdraw** - Remove money from your account
- **Transfer** - Send money to another account
- **Transaction History** - View recent transactions
- **Logout** - Exit your session

## Technical Implementation

### Object-Oriented Design

**Account Class**
- Manages individual account data
- Handles deposits, withdrawals, and balance tracking
- Implements password hashing and verification
- Maintains transaction history

**Bank Class**
- Manages multiple accounts
- Handles authentication and sessions
- Implements fund transfers
- Manages data persistence

### Security Implementation
- Passwords are hashed using SHA-256 before storage
- No plain-text passwords stored
- Session-based authentication
- Input validation for all operations

### Data Persistence
- Account data stored in JSON format
- Automatic save after each transaction
- Transaction history with timestamps
- Supports multiple accounts

## Sample Workflow

```
1. Create Account
   → Name: John Doe
   → Password: securepass123
   → Account Number: ACC000001

2. Login
   → Account: ACC000001
   → Password: securepass123

3. Deposit
   → Amount: $1000

4. Create Second Account
   → Name: Jane Smith
   → Account Number: ACC000002

5. Transfer Funds
   → From: ACC000001
   → To: ACC000002
   → Amount: $250

6. View Transaction History
   → See all transactions with timestamps
```

## Error Handling

The system handles various error scenarios:
- Invalid account numbers
- Incorrect passwords
- Insufficient funds
- Invalid transaction amounts
- Data file corruption

## Future Enhancements

Potential improvements for this project:
- [ ] Interest calculation on savings
- [ ] Different account types (Savings, Checking, Business)
- [ ] Transaction limits and alerts
- [ ] Account statements in PDF format
- [ ] Multi-currency support
- [ ] Database integration (PostgreSQL/MySQL)
- [ ] REST API for remote access
- [ ] Web-based interface
- [ ] Email notifications
- [ ] Two-factor authentication

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## License

This project is open-source and available for educational purposes.

## Author

Created as part of a banking system demonstration project (December 2024 - January 2025)

## Contact

For questions or support, please create an issue in the project repository.