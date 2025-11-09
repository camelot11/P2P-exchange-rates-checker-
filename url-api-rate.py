import requests


def get_mosca_rates():
    url = "https://moscaex.online/api2/usdt_rate"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        buy_rate = data.get('buy')
        sell_rate = data.get('sell')

        if buy_rate is not None and sell_rate is not None:
            return buy_rate, sell_rate
        else:
            print("Reload please, API isn't working")
            return None, None

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None, None
    except ValueError as e:
        print(f"JSON error: {e}")
        return None, None

if __name__ == "__main__":
    buy, sell = get_mosca_rates()

    if buy and sell:
        print(f"Actual rates from Mosca:")
        print(f"Purchase USDT: {buy} RUB")
        print(f"Sell USDT: {sell} RUB")
    else:
        print("Couldn't load exchange rates from Mosca")