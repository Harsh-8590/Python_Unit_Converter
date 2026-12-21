rates_to_inr = {
    "INR": 1,
    "USD": 85,
    "EUR": 92,
    "GBP": 108,
    "JPY": 0.57,
}

factors = {
    3: ("Kilometers", "Miles", 0.621371),
    4: ("Miles", "Kilometers", 1 / 0.621371),
    5: ("Kilograms", "Pounds", 2.20462),
    6: ("Pounds", "Kilograms", 1 / 2.20462),
}

def get_value(allow_negative=False):
    while True:
        try:
            value = float(input("Enter Value : "))
            if value < 0 and not allow_negative:
                print("Please enter a positive value!")
                continue
            return value
        except ValueError:
            print("Enter a valid numeric Value!")

def c_to_f():
    value = get_value(True)
    result = value * (9 / 5) + 32
    print(f"{value:.2f} Celsius = {result:.2f} Fahrenheit")

def f_to_c():
    value = get_value(True)
    result = (value - 32) * 5 / 9
    print(f"{value:.2f} Fahrenheit = {result:.2f} Celsius")

def convert(choice):
    From_Unit, To_Unit, Factor = factors[choice]
    value = get_value()
    result = value * Factor
    print(f"{value:.2f} {From_Unit} = {result:.2f} {To_Unit}")

def get_currency(message):
    while True:
        Curr = input(message).strip().upper()
        if Curr in rates_to_inr:
            return Curr
        print("Enter Correct Currency Spelling")

def currency_convert():
    print("Available Currencies:", ", ".join(rates_to_inr.keys()))
    value = get_value()
    From_Curr = get_currency("Enter From which Currency : ")
    To_Curr = get_currency("Enter To which Currency : ")
    amt_in = value * rates_to_inr[From_Curr]
    result = amt_in / rates_to_inr[To_Curr]
    print(f"{value:.2f} {From_Curr} = {result:.2f} {To_Curr}")

def get_choice():
    while True:
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. km to miles")
        print("4. miles to km")
        print("5. kg to Pound")
        print("6. Pound to kg")
        print("7. Currency Conversion")
        print("8. Exit")

        try:
            choice = int(input("Enter Your Choice : "))
        except ValueError:
            print("Please enter a valid menu number!")
            continue

        match choice:
            case 1:
                c_to_f()
            case 2:
                f_to_c()
            case 3 | 4 | 5 | 6:
                convert(choice)
            case 7:
                currency_convert()
            case 8:
                print("Visit Again!")
                break
            case _:
                print("Choose a number between 1 and 8.")

get_choice()
