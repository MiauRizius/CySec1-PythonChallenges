# This time your task is to implement elgamal decryption.
# For this you should write a function called elgamal_decrypt,
# which takes the private-key (again as a tuple of p, g and x) and the message
# (as the tuple of C1 and C2). Your function should return the decrypted message.

def elgamal_decrypt(private_key: tuple[int, int, int], message: tuple[int, int]) -> int:
    p = private_key[0]
    g = private_key[1]
    x = private_key[2]
    h = pow(g, x) % p

    C1 = message[0]
    C2 = message[1]

    K = pow(C1, x) % p

    M = (C2 * pow(K, -1, p)) % p
    return M
