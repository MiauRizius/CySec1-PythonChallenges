from pwn import *

p = remote("stock.saarland", 31337)

print(p.recvline())

p.interactive()