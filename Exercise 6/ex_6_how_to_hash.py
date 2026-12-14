# In this exercise you will get to develop your own simple hashing algorithm, loosely based on the middle-square method.
# For this, you should create a function called simple_hash, which takes as its argument the string you want to hash. You algorithm should then proceed as follows:
# 1. Initialize a counter to 42 (essentially your IV)
# 2. Go through the given string and add to the counter each characters ascii value multiplied with it's position in the string.
# For example 'Hi' -> 42 + ( 72 * 1 ) + ( 105 * 2 )
# 3. You will then repeatedly square the resulting number, until that number when represented in hexadecimal without any trailing zeros, has more than 128 digits (making sure to square at least once).
# 4. You should then return the last 64 hex-digits of that number (again without the trailing zeros) as your resulting hash.
def simple_hash(txt: str) -> str:
    val = 42

    for idx, c in enumerate(txt):
        val += (ord(c) * (idx + 1))


    val = val ** 2
    while len(str(hex(val)).lstrip("0x").rstrip("0")) <= 128:
        val = val ** 2

    print(str(hex(val)).lstrip("0x").rstrip("0"))
    print(str(hex(val)).lstrip("0x").rstrip("0")[::-1][:64][::-1])

    return str(hex(val)).lstrip("0x").rstrip("0")[::-1][:64][::-1]


    # TODO: implement
    # remember that the '0x' part is not considered part of the hex-number
    pass

# simple_hash("HCgCKbUmHLDIaQadgwcRIlxlNhmQldXrbKggkceEnbOda")
# simple_hash("pjHuSpsASCscDjIBAyQDZozOgKhbAMFyyuQdDCtnMUEVjmwwAaByHQPpoDOlQdDOqfIWPqjrbsfHfrLrhNxKkEHzOmGTFOOSdPwitXSXCI")