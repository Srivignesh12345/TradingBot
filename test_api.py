from bot.client import BinanceFuturesClient

client = BinanceFuturesClient()

try:
    result = client.get_account_info()
    print(result)
except Exception as e:
    print(e)