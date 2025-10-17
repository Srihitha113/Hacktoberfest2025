import requests

amount = float(input("Enter amount: "))
from_curr = input("From currency (e.g. USD): ").upper()
to_curr = input("To currency (e.g. INR): ").upper()

url = f"https://api.exchangerate-api.com/v4/latest/{from_curr}"
data = requests.get(url).json()

if to_curr in data['rates']:
    converted = amount * data['rates'][to_curr]
    print(f"{amount} {from_curr} = {converted:.2f} {to_curr}")
else:
    print("Invalid currency code!")
