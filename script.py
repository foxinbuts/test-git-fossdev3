# Added function in script.py

def calculate_tax(amount, rate):
    """Calculate tax based on amount and rate"""
    return amount * rate / 100

def main():
    print("Script running...")
    tax = calculate_tax(1000, 20)
    print(f"Tax: {tax}")

if __name__ == "__main__":
    main()
