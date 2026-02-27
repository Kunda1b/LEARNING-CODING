# Sample transaction data: each tuple is (amount, description)
data = [
  (749.17, "Investment Return"),
  (-11.54, "Utilities"),
  (-247.58, "Online Shopping"),
  (981.17, "Investment Return"),
  (-410.65, "Rent"),
  (310.60, "Rent"),
  (563.70, "Gift"),
  (220.79, "Salary"),
  (-49.85, "Car Maintenance"),
  (308.49, "Salary"),
  (-205.55, "Car Maintenance"),
  (870.64, "Salary"),
  (-881.51, "Utilities"),
  (518.14, "Salary"),
  (-264.66, "Groceries")
]

def print_transactions(transactions):
  """Print all transactions in a formatted list."""
  for transaction in transactions:
    amount, statement = transaction
    print(f"${amount} - {statement}")

print_transactions(data)

def print_summary(transactions):
  """Print summary of total deposits, withdrawals, and balance."""
  deposits = [transaction[0] for transaction in transactions if transaction[0] >= 0]
  total_deposited = sum(deposits)
  print(f"Total Deposited: ${total_deposited}")
  withdrawals = [transaction[0] for transaction in transactions if transaction[0] < 0]
  total_withdrawn = sum(withdrawals)
  print(f"Total Withdrawn: ${total_withdrawn}")
  balance = total_deposited + total_withdrawn
  print(f"Balance: ${balance}")

print_summary(data)

def analyze_transactions(transactions):
  """Analyze transaction data to find patterns and averages."""
  # Sort a copy to avoid modifying the original list
  sorted_transactions = sorted(transactions)
  largest_withdrawal = sorted_transactions[0]
  largest_deposit = sorted_transactions[-1]
  print(f"Largest withdrawal: {largest_withdrawal}")
  print(f"Largest deposit: {largest_deposit}")

  deposits = [transaction[0] for transaction in transactions if transaction[0] >= 0]
  total_deposit = sum(deposits)
  average_deposit = total_deposit / len(deposits) if deposits else 0
  print(f"Average deposit: ${average_deposit:.2f}")

  withdrawals = [transaction[0] for transaction in transactions if transaction[0] < 0]
  total_withdrawal = sum(withdrawals)
  average_withdrawal = total_withdrawal / len(withdrawals) if withdrawals else 0
  print(f"Average withdrawal: ${average_withdrawal:.2f}")

analyze_transactions(data)

# Interactive menu for transaction analysis
print("\nTransaction Analyzer")
while True:
  print("\nChoose an option:")
  print("1. Print summary (type 'print')")
  print("2. Analyze transactions (type 'analyze')")
  print("3. Stop program (type 'stop')")
  choice = input("Enter your option: ")
  if choice.lower() == "print":
    print_summary(data)
  elif choice.lower() == "analyze":
    analyze_transactions(data)
  elif choice.lower() == "stop":
    break
  else:
    print("Invalid choice")