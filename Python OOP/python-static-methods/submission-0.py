class CurrencyConverter:
    rates = {  
        'EUR': 1.20,  # 1 EUR = 1.20 USD
        'JPY': 0.01   # 1 JPY = 0.01 USD
    } # Class attribute
    def __init__(self, country: str):
        if not self.is_valid_country(country):
            raise ValueError(f"Invalid country: {country}")

    # TODO: Implement the static method `to_usd`
    @staticmethod
    def is_valid_country(country: str):
        if country in CurrencyConverter.rates.keys():
            return True
        return False
        
    @staticmethod
    def to_usd(money:float, country:str):
        return money*CurrencyConverter.rates[country]
    

print(f"100 EUR = {CurrencyConverter.to_usd(100, 'EUR')} USD")     # 120 USD
print(f"100 JPY = {CurrencyConverter.to_usd(100, 'JPY')} USD")     # 1 USD
