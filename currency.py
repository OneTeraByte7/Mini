import json
import os
from datetime import datetime

RATES_FILE = "rates.json"
HISTORY_FILE = "history.json"

rates = {
    "USD": 1.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "INR": 83.12,
    "JPY": 149.50,
    "AUD": 1.52
}

history = []


def load_rates():
    global rates
    if os.path.exists(RATES_FILE):
        try:
            with open(RATES_FILE, "r") as f:
                rates = json.load(f)
                print("Rates loaded!")
        except:
            print("Could not read rates file, using defaults")
    else:
        save_rates()
        print("Default rates created")


def save_rates():
    try:
        with open(RATES_FILE, "w") as f:
            json.dump(rates, f, indent=4)
    except:
        print("ERROR saving rates")


def load_history():
    global history
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r") as f:
                history = json.load(f)
        except:
            history = []


def save_history():
    try:
        with open(HISTORY_FILE, "w") as f:
            json.dump(history, f, indent=4)
    except:
        print("ERROR saving history")


def convert_currency(amount, from_code, to_code):
    try:
        amt = float(amount)
    except:
        print("Amount must be a number")
        return None

    from_code = from_code.upper()
    to_code = to_code.upper()

    if from_code not in rates or to_code not in rates:
        print("ERROR: Currency not found")
        return None

    usd_amount = amt / rates[from_code]
    result = usd_amount * rates[to_code]

    entry = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "from_currency": from_code,
        "to_currency": to_code,
        "amount": amt,
        "result": round(result, 2)
    }
    history.append(entry)
    save_history()
    return result


def add_rate(code, rate):
    try:
        rates[code.upper()] = float(rate)
        save_rates()
        print("Rate updated!")
    except:
        print("ERROR updating rate")


def show_rates():
    print("\n========== CURRENCY RATES ==========")
    for currency in sorted(rates.keys()):
        print(currency + " : " + str(rates[currency]))
    print("====================================\n")


def show_history():
    if len(history) == 0:
        print("No history found!")
        return
    print("\n========== CONVERSION HISTORY ==========")
    for h in history[-10:]:
        print("[" + h["date"] + "] " + str(h["amount"]) + " " + h["from_currency"] + " = " + str(h["result"]) + " " + h["to_currency"])
    print("========================================\n")


def main_menu():
    while True:
        print("\n===== CURRENCY CONVERTER =====")
        print("1. Convert Currency")
        print("2. View All Rates")
        print("3. Add/Update Rate")
        print("4. View History")
        print("5. Exit")
        print("==============================")
        choice = input("\nEnter choice (1-5): ")

        if choice == "1":
            amt = input("Enter amount: ")
            from_c = input("From currency: ")
            to_c = input("To currency: ")
            result = convert_currency(amt, from_c, to_c)
            if result:
                print("\n" + amt + " " + from_c.upper() + " = " + str(round(result, 2)) + " " + to_c.upper())
        elif choice == "2":
            show_rates()
        elif choice == "3":
            code = input("Currency code: ")
            rate = input("Rate to USD: ")
            add_rate(code, rate)
        elif choice == "4":
            show_history()
        elif choice == "5":
            print("\nThank you!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    load_rates()
    load_history()
    main_menu()