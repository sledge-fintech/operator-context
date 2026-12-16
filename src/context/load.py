import json
def known():
    return json.load(open("context/known-wallets.json"))
