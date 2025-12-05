from web3 import Web3

RPC_URL = "https://mainnet.base.org"
w3 = Web3(Web3.HTTPProvider(RPC_URL))

PRIVATE_KEY = "PUT_YOUR_KEY_HERE"
ACCOUNT = w3.eth.account.from_key(PRIVATE_KEY)

def send_example_tx():
    tx = {
        "to": ACCOUNT.address,
        "value": w3.to_wei(0, 'ether'),
        "gas": 21000,
        "nonce": w3.eth.get_transaction_count(ACCOUNT.address),
        "gasPrice": w3.eth.gas_price,
        "chainId": 8453
    }

    signed = ACCOUNT.sign_transaction(tx)
    tx_hash = w3.eth.send_raw_transaction(signed.rawTransaction)
    print("TX sent:", tx_hash.hex())

if __name__ == "__main__":
    send_example_tx()
