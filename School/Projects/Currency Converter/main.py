# Define the exchange rates
exchange_rates = {
	'usd': 1,
	'eur': 0.81,
	'cad': 1.29,
	'inr': 65.2,
	'jpy': 105.75,
	'vnd': 22750,
	'krw': 1079.43,
	'btc': 0.000088
}

def convert_currency():
	print(f"Exchangeable currency: {', '.join(exchange_rates.keys()).upper()}")
	print()


if __name__ == "__main__":
	convert_currency()