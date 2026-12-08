from pwn import *

def run(a: int):
    p = remote("stock.saarland", 31337)
    p.recvuntil(b"commas.\r\n")

    a = 0
    a = 740
    a = 1480
    a = 2220
    a = 2960

    for start in range(a, 5000, 74):
        payload = ",".join(map(str, range(start, start + 74))).encode()

        p.sendline(payload)

        response = p.recvuntil(b"tries left.\r\n", timeout=5)

        print(repr(response))

    p.close()

for a in [0, 740]:
    run(a)