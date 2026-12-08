print(__file__)

def sdsd():
    str(__file__).lower().replace("/Jail.py", "/flag.txt")

with getattr(__builtins__, "o"+"pen")(str(__file__).replace("/challenge/jail.py", "/flag.txt"), "r") as f: print(getattr(f, "r"+"ead")(), end='')