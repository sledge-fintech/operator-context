import json, os
def known():
    p = "context/known-wallets.json"
    if not os.path.exists(p):
        raise RuntimeError("missing known-wallets.json")
    return json.load(open(p))
