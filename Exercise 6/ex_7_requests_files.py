# Write a function requests_files(nonce). Follow the instructions provided by https://python.cysec1.de/challenges/upload_file.
# Make sure to post the nonce parameter through a regular POST request along the file
# Hint: For this task you are allowed to import and use the sha1 function from the hashlib module
# Hint: Use the files parameter that takes a dictionary from the target field to a tuple of filename and filecontent.
# If done correctly, the server returns a JSON with an 'hmac' field; return the value of that field.

from hashlib import sha1
import requests


def requests_files(nonce: str) -> str:
    sess = requests.Session()
    test = sess.get("https://python.cysec1.de/challenges/upload_file").json()
    sortL = sorted(test["unsorted_lists"])
    content = "".join(sortL)
    hashV = sha1(content.encode()).hexdigest()
    res = sess.post(
        "https://python.cysec1.de/challenges/upload_file",
        files={"file_upload": (test["target_filename"], hashV)},
        data={"nonce": nonce}
    )
    return res.json()["hmac"]
