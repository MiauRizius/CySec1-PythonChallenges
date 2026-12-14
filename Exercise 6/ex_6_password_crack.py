# In this exercise you will get to bruteforce some md5-hashes using a dictionary-attack.
# For this you should create a function called crack_password, which takes the hex-encoded md5-hash of a password and a path to a wordlist.
# This file simply consists of commonly used passwords, one per line.
# You should then try out all of the passwords and if one of the passwords hash matches the given one, return the recovered password.
# If none of the passwords in the file match the given hash you should return an empty string.

from hashlib import md5


def crack_password(correct_hash: str, wordlist: str) -> str:
    with open(wordlist) as f:
        for w in f.readlines():
            if md5(w.rstrip("\n").encode()).hexdigest() == correct_hash: return w.rstrip("\n")
    return ""