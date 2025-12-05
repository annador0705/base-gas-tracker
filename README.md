# Base Gas Tracker

A simple Python tool to monitor gas prices on **Base (Coinbase L2)** network.

## Features
- Fetch real-time Base gas price
- Calculate average gas price for last 60 minutes
- Recommend gas price for fast/medium/cheap transactions
- Provide a simple example to send a transaction via Base RPC

## Requirements
```
pip install -r requirements.txt
```

## Run
```
python gas_tracker.py
```

## Send Example Transaction
Edit your private key inside `send_tx_example.py` and run:
```
python send_tx_example.py
```

## Powered by
- Base RPC: https://developer.base.org
- Python 3.10+
