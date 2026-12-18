RATES_FROM_PHP = {
    "USD": 60.00,
    "EUR": 70.00,
    "AUD": 40.00,
}


def convert(amount: float, to_currency: str) -> float:
    """Convert Philippine Pesos to another currency."""
    return amount / RATES_FROM_PHP[to_currency]


def main() -> None:
    print("Currency Converter (PHP to USD, EUR, AUD)")
    print("Exchange rates are sample rates and may change.")

    while True:
        print("\nAvailable currencies:")
        print("USD - US Dollar")
        print("EUR - Euro")
        print("AUD - Australian Dollar")

        to_currency = input(
            "\nConvert PHP to (USD/EUR/AUD) or Q to quit: "
        ).strip().upper()

        if to_currency == "Q":
            print("Goodbye!")
            break

        if to_currency not in RATES_FROM_PHP:
            print("Please choose USD, EUR, or AUD.\n")
            continue

        try:
            amount = float(input("Amount in PHP: "))

            if amount < 0:
                raise ValueError

        except ValueError:
            print("Please enter a non-negative number.\n")
            continue

        result = convert(amount, to_currency)

        print(f"\n{amount:.2f} PHP = {result:.2f} {to_currency}")


if __name__ == "__main__":
    main()