# Unit Converter (Python CLI)

A command-line unit converter built with Python. It converts temperature, distance, weight and currency values through a simple menu, with input validation so the program never crashes on bad input.

## Features

- **Temperature:** Celsius ↔ Fahrenheit
- **Distance:** Kilometers ↔ Miles
- **Weight:** Kilograms ↔ Pounds
- **Currency:** INR, USD, EUR, GBP, JPY (converted through INR as the base currency)
- Input validation for numbers, menu choices and currency codes
- Results rounded to 2 decimal places
- Runs in a loop until the user chooses Exit

## Concepts Practiced

- Functions and return values
- `while` loops and menu-driven programs
- Exception handling (`try/except`)
- Dictionaries
- `match/case` statements
- f-string formatting

## Requirements

- Python 3.10 or higher (the program uses `match/case`)

## Example Usage

```
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. km to miles
4. miles to km
5. kg to Pound
6. Pound to kg
7. Currency Conversion
8. Exit
Enter Your Choice : 3
Enter Value : 10
10.00 Kilometers = 6.21 Miles
```

```
Enter Your Choice : 7
Enter Value : 100
Enter From which Currency : USD
Enter To which Currency : INR
100.00 USD = 8500.00 INR
```

## Note on Currency Rates

Exchange rates are fixed values stored in the `rates_to_inr` dictionary and are **not live**. Edit them in the code to update, or add new currencies by adding a new entry.

## Possible Future Improvements

- Fetch live exchange rates from an API
- Store conversion factors in a dictionary to reduce repeated code
- Add more units (liters, gallons, meters, feet)
- Add a conversion history
- Write unit tests with `pytest`

## Author
Harsh Kuhikar
