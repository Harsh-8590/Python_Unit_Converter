# Unit Converter

rates_to_inr = {
    "INR": 1,
    "USD": 85,
    "EUR": 92,
    "GBP": 108,
    "JPY": 0.57,
}

def get_choice():
    while True:
        try:
            print("1. Celsius to Fahrenheit\n2.Fahrenheit to Celsius\n3. km to miles\n4. miles to km\n5. kg to Pound\n6. Pound to kg\n7. Currency Conversion\n8. Exit")
            choice = input("Enter Your Choice : ")
            choice  = int(choice)
            match choice:
                case 1:
                    result,value = c_to_f()
                    print(f"{value} Celsius = {result:.2f} Fahrenheit")
                case 2:
                    result,value = f_to_c()
                    print(f"{value} Fahrenheit = {result:.2f} Celsius")
                case 3:
                    result,value = km_to_miles()
                    print(f"{value} Kilometer = {result:.2f} Miles")
                case 4:
                    result,value = miles_to_km()
                    print(f"{value} Miles = {result:.2f} Kilometer")
                case 5:
                    result,value = kg_to_pound() 
                    print(f"{value} Kilogram = {result:.2f} Pound")
                case 6:
                    result,value = pound_to_kg() 
                    print(f"{value} Pound = {result:.2f} Kilogram")
                case 7:
                    value = get_value()
                    From_Curr, To_curr = Currency()
                    amt_in = value*rates_to_inr[From_Curr]
                    result = amt_in/rates_to_inr[To_curr]
                    print(f"{value:.2f} {From_Curr} = {result:.2f} {To_curr}")
                case 8:
                    print("Visit Again!")
                    break
                case _:
                    print("Choose a number between 1 and 8.")       
        except ValueError:
            print("Please enter a valid menu number!")
def get_value():
    while True:
        try:
            value = input("Enter Value : ")
            value = float(value)
            if value < 0:
                print("Please enter a positive value!")
                continue
            return (value)
        except ValueError:
            print("Enter a valid  numeric Value!")

def c_to_f():
    value = get_value()
    result = value*(9/5)+32
    return result,value

def f_to_c():
    value = get_value()
    result =  (value - 32) * 5 / 9
    return result,value

def km_to_miles():
    value = get_value()
    result = value * 0.621371
    return result,value

def miles_to_km():
    value = get_value()
    result = value / 0.621371
    return result,value

def kg_to_pound():
    value = get_value()
    result = value*2.205
    return result,value

def pound_to_kg():
    value = get_value()
    result = value*0.454
    return result,value

def Currency():
    print("Available Currencies:", ", ".join(rates_to_inr.keys()))
    while True:
        From_Curr = input("Enter From which Currency : ").upper()
        if From_Curr in rates_to_inr:
            break  # valid, leave this loop
        print("Enter Correct Currency Spelling")

    while True:
        To_curr = input("Enter To which Currency : ").upper()
        if To_curr in rates_to_inr:
            break  # valid, leave this loop
        print("Enter Correct Currency Spelling")

    return From_Curr, To_curr

get_choice()
