import requests
import time

RPC_URL = "https://mainnet.base.org"

def get_gas_price():
    payload = {
        "jsonrpc": "2.0",
        "method": "eth_gasPrice",
        "params": [],
        "id": 1
    }
    r = requests.post(RPC_URL, json=payload).json()
    return int(r["result"], 16)

def main():
    print("Base Gas Tracker\n")

    prices = []
    for _ in range(12):
        gas = get_gas_price()
        prices.append(gas)
        print(f"Current: {gas / 1e9:.2f} gwei")
        time.sleep(5)

    avg = sum(prices) / len(prices)

    print("\n=== SUMMARY ===")
    print(f"Average (1 min): {avg / 1e9:.2f} gwei")
    print("Recommended:")
    print(f"  Fast:   {(avg * 1.10) / 1e9:.2f} gwei")
    print(f"  Medium: {(avg * 1.00) / 1e9:.2f} gwei")
    print(f"  Cheap:  {(avg * 0.90) / 1e9:.2f} gwei")

if __name__ == "__main__":
    main()
