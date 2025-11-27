import sys

if len(sys.argv) == 3:
    script_name = sys.argv[0]
    balance = float(sys.argv[1])
    amount = float(sys.argv[2])
    print("User provided input values:")
else:
    script_name = sys.argv[0]
    balance = 1000.0
    amount = 250.0
    print("No input given — using default values:")

updated_balance = initial_balance + deposit_amount

print("\n--- Bank Account Balance ---")
print("Script Name:", script_name)
print("Initial Balance:", balance)
print("Deposit Amount:", amount)
print("Updated Balance:", updated_balance)
