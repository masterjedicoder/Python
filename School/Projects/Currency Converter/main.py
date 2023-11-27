# Define the exchange rates
exchange_rates = {
	'usd': 1,
	'eur': 0.91,  
	'cad': 1.36,  
	'inr': 83.34,  
	'jpy': 149.44,  
	'vnd': 24260,  
	'krw': 1302.97,  
	'btc': 0.000026,  
	'cny': 7.15,  
	'gbp': 0.79,  
	'aud': 1.52,  
	'brl': 4.90,  
	'zar': 18.82,  
	'mxn': 17.10,  
	'nzd': 1.65,  
	'sgd': 1.34,  
	'thb': 35.29,  
	'myr': 4.68,  
	'idr': 15560.00,  
	'twd': 31.66,  
	'hkd': 7.79,  
	'rub': 89.30,  
	'php': 55.42  
}


def getSetup():
    print("""
        	Currency Converter

This code will convert the units to what you desire

        """)

def get_currency_input(user_input):
    while True:
        currency = str(input(user_input)).lower()
        if currency in exchange_rates:
            return currency
        else:
            print(f"We are sorry but...!")
            print(f"We do not trade {currency}!")

def get_amount_input():
    while True:
        try:
            return float(input("Enter the amount of money: "))
        except ValueError:
            print("Invalid input. Please enter a number.")

def convert_currency():
    print(f"Exchangeable currency: {', '.join(exchange_rates.keys()).upper()}")
    current_currency = get_currency_input("Enter the current currency: ")
    target_currency = get_currency_input("Enter the target currency: ")
    amount = get_amount_input()
    converted_amount = (amount / exchange_rates[current_currency]) * exchange_rates[target_currency]
    print(f"{amount:,.2f} {current_currency.upper()} is {converted_amount:,.2f} {target_currency.upper()}")
	

def main():
	getSetup()
	convert_currency()

if __name__ == "__main__":
	main()