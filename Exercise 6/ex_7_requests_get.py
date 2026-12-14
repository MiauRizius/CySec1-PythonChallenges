# Write a function requests_get(nonce). This should make a GET request to https://python.cysec1.de/challenges/signer?nonce=<nonce>.
# If done correctly, the answer is a JSON, which contains a key called hmac. The value of that entry should be returned.
# Hint: requests can help you automatically encode GET parameters

import requests


def requests_get(nonce: str) -> str:
    return requests.get(f"https://python.cysec1.de/challenges/signer", params={"nonce": nonce}).json()["hmac"]