
# Simple Interest Calculator

def calculate_simple_interest(principal, rate, time):
    """Calculate simple interest."""
    simple_interest = (principal * rate * time) / 100
    total_amount = principal + simple_interest

    return simple_interest, total_amount


def main():
    print("=" * 40)
    print("       SIMPLE INTEREST CALCULATOR")
    print("=" * 40)

    try:
        principal = float(input("Enter Principal Amount: "))
        rate = float(input("Enter Annual Interest Rate (%): "))
        time = float(input("Enter Time (in years): "))

        if principal <= 0 or rate < 0 or time < 0:
            print("\nError: Enter a positive principal and non-negative rate and time.")
            return

        interest, total = calculate_simple_interest(
            principal, rate, time
        )

        print("\n----------- RESULT -----------")
        print(f"Principal Amount : Rs. {principal:.2f}")
        print(f"Interest Rate    : {rate:.2f}%")
        print(f"Time             : {time:.2f} years")
        print(f"Simple Interest  : Rs. {interest:.2f}")
        print(f"Total Amount     : Rs. {total:.2f}")
        print("------------------------------")

    except ValueError:
        print("\nError: Please enter valid numeric values.")


if __name__ == "__main__":
    main()
