
# 🏧 SBI ATM Simulation (Python)

A console-based ATM simulation built using Python that replicates core banking operations for both **Savings** and **Current** accounts.

## 🚀 Features
* **Account Selection:** Supports both Savings Account and Current Account workflows.
* **Authentication:** Password verification before processing withdrawals or deposits.
* **Cash Withdrawal:** Enforces account-specific minimum/maximum transaction limits and checks available balance.
* **Cash Deposit:** Validates deposit limits and updates account balance.
* **Balance Inquiry:** Option to check updated account balance immediately after a transaction (`#` for withdrawal, `$` for deposit).
* **Transaction Cancellation & Exit:** Allows users to cancel mid-transaction (`*` or `@`) or exit the ATM loop (`0`).

## ⚙️ Account Rules & Limits

| Account Type | Min Withdrawal | Max Withdrawal | Min Deposit | Max Deposit |
| :--- | :--- | :--- | :--- | :--- |
| **Savings Account** | ₹100 | ₹50,000 | ₹500 | ₹2,00,000 |
| **Current Account** | ₹1,000 | ₹5,00,000 | ₹5,000 | ₹20,00,000 |

## 🛠️ Technologies Used
* **Python 3** (Loops, Conditional Statements, User Input Handling, String Formatting)

## ▶️ How to Run
1. Clone or download the repository.
2. Open a terminal in the project folder and run:
   ```bash
   python day3.py
   ```
