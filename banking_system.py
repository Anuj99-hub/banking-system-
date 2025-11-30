import hashlib
import json
import os
from datetime import datetime
from typing import Dict, Optional

class Account:
    def __init__(self, account_number: str, name: str, password: str, balance: float = 0.0):
        self.account_number = account_number
        self.name = name
        self.password_hash = self._hash_password(password)
        self.balance = balance
        self.transaction_history = []
    
    def _hash_password(self, password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()
    
    def verify_password(self, password: str) -> bool:
        return self.password_hash == self._hash_password(password)
    
    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            print("❌ Invalid amount. Must be positive.")
            return False
        self.balance += amount
        self._add_transaction("DEPOSIT", amount)
        print(f"✅ Deposited ${amount:.2f}. New balance: ${self.balance:.2f}")
        return True
    
    def withdraw(self, amount: float) -> bool:
        if amount <= 0:
            print("❌ Invalid amount. Must be positive.")
            return False
        if amount > self.balance:
            print("❌ Insufficient funds.")
            return False
        self.balance -= amount
        self._add_transaction("WITHDRAWAL", amount)
        print(f"✅ Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")
        return True
    
    def _add_transaction(self, trans_type: str, amount: float, description: str = ""):
        self.transaction_history.append({
            "type": trans_type,
            "amount": amount,
            "balance": self.balance,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "description": description
        })
    
    def get_balance(self) -> float:
        return self.balance
    
    def to_dict(self) -> dict:
        return {
            "account_number": self.account_number,
            "name": self.name,
            "password_hash": self.password_hash,
            "balance": self.balance,
            "transaction_history": self.transaction_history
        }


class Bank:
    def __init__(self, data_file: str = "bank_data.json"):
        self.accounts: Dict[str, Account] = {}
        self.data_file = data_file
        self.logged_in_account: Optional[Account] = None
        self._load_data()
    
    def _load_data(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    for acc_num, acc_data in data.items():
                        account = Account(
                            acc_data['account_number'],
                            acc_data['name'],
                            ""
                        )
                        account.password_hash = acc_data['password_hash']
                        account.balance = acc_data['balance']
                        account.transaction_history = acc_data.get('transaction_history', [])
                        self.accounts[acc_num] = account
            except Exception as e:
                print(f"⚠️ Error loading data: {e}")
    
    def _save_data(self):
        try:
            data = {acc_num: acc.to_dict() for acc_num, acc in self.accounts.items()}
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"⚠️ Error saving data: {e}")
    
    def create_account(self, name: str, password: str) -> Optional[str]:
        account_number = f"ACC{len(self.accounts) + 1:06d}"
        if len(password) < 6:
            print("❌ Password must be at least 6 characters.")
            return None
        
        account = Account(account_number, name, password)
        self.accounts[account_number] = account
        self._save_data()
        print(f"✅ Account created successfully! Your account number: {account_number}")
        return account_number
    
    def login(self, account_number: str, password: str) -> bool:
        if account_number not in self.accounts:
            print("❌ Account not found.")
            return False
        
        account = self.accounts[account_number]
        if not account.verify_password(password):
            print("❌ Invalid password.")
            return False
        
        self.logged_in_account = account
        print(f"✅ Welcome, {account.name}!")
        return True
    
    def logout(self):
        if self.logged_in_account:
            print(f"👋 Goodbye, {self.logged_in_account.name}!")
            self.logged_in_account = None
    
    def transfer(self, to_account_number: str, amount: float) -> bool:
        if not self.logged_in_account:
            print("❌ Please login first.")
            return False
        
        if to_account_number not in self.accounts:
            print("❌ Recipient account not found.")
            return False
        
        if amount <= 0:
            print("❌ Invalid amount.")
            return False
        
        if self.logged_in_account.balance < amount:
            print("❌ Insufficient funds.")
            return False
        
        from_account = self.logged_in_account
        to_account = self.accounts[to_account_number]
        
        from_account.balance -= amount
        to_account.balance += amount
        
        from_account._add_transaction("TRANSFER_OUT", amount, f"To: {to_account_number}")
        to_account._add_transaction("TRANSFER_IN", amount, f"From: {from_account.account_number}")
        
        self._save_data()
        print(f"✅ Transferred ${amount:.2f} to {to_account_number}")
        print(f"   New balance: ${from_account.balance:.2f}")
        return True
    
    def show_transaction_history(self):
        if not self.logged_in_account:
            print("❌ Please login first.")
            return
        
        history = self.logged_in_account.transaction_history
        if not history:
            print("📋 No transactions yet.")
            return
        
        print("\n" + "="*70)
        print("TRANSACTION HISTORY".center(70))
        print("="*70)
        for trans in history[-10:]:
            print(f"\n{trans['timestamp']}")
            print(f"Type: {trans['type']}")
            print(f"Amount: ${trans['amount']:.2f}")
            print(f"Balance: ${trans['balance']:.2f}")
            if trans['description']:
                print(f"Details: {trans['description']}")
            print("-"*70)


def main():
    bank = Bank()
    
    while True:
        if not bank.logged_in_account:
            print("\n" + "="*50)
            print("BANKING SYSTEM".center(50))
            print("="*50)
            print("1. Create Account")
            print("2. Login")
            print("3. Exit")
            print("="*50)
            
            choice = input("Choose an option: ").strip()
            
            if choice == "1":
                name = input("Enter your name: ").strip()
                password = input("Enter password (min 6 chars): ").strip()
                bank.create_account(name, password)
            
            elif choice == "2":
                acc_num = input("Enter account number: ").strip()
                password = input("Enter password: ").strip()
                bank.login(acc_num, password)
            
            elif choice == "3":
                print("Thank you for using our banking system!")
                break
            
            else:
                print("❌ Invalid option.")
        
        else:
            print("\n" + "="*50)
            print(f"LOGGED IN: {bank.logged_in_account.name}".center(50))
            print("="*50)
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Transfer Funds")
            print("5. Transaction History")
            print("6. Logout")
            print("="*50)
            
            choice = input("Choose an option: ").strip()
            
            if choice == "1":
                balance = bank.logged_in_account.get_balance()
                print(f"\n💰 Current Balance: ${balance:.2f}")
            
            elif choice == "2":
                try:
                    amount = float(input("Enter amount to deposit: $"))
                    bank.logged_in_account.deposit(amount)
                    bank._save_data()
                except ValueError:
                    print("❌ Invalid amount.")
            
            elif choice == "3":
                try:
                    amount = float(input("Enter amount to withdraw: $"))
                    bank.logged_in_account.withdraw(amount)
                    bank._save_data()
                except ValueError:
                    print("❌ Invalid amount.")
            
            elif choice == "4":
                to_acc = input("Enter recipient account number: ").strip()
                try:
                    amount = float(input("Enter amount to transfer: $"))
                    bank.transfer(to_acc, amount)
                except ValueError:
                    print("❌ Invalid amount.")
            
            elif choice == "5":
                bank.show_transaction_history()
            
            elif choice == "6":
                bank.logout()
            
            else:
                print("❌ Invalid option.")


if __name__ == "__main__":
    main()