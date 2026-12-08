#!/usr/bin/python3
from Crypto.Hash import SHA256
import random
import binascii

secret = ''
outer_secret = ''


def process(user_input):
    arr = user_input.split(',')
    # since we are secure, we only allow a length of 0x4a
    if len(arr) != 0x4a:
        print('You are trying to cheat on us? We need a list of length 0x4a. Poor hacker...')
        return None

    with open('main.py', 'rt') as source:
        data = source.read()

    try:
        arr = [int(i) for i in arr if 0 <= int(i) < len(data)]
    except ValueError:
        # we are just printing real random stuff to confuse those script kiddies, right?
        print('You are trying to cheat on us? We need a list of integers. Poor hacker...' +
              'You don\'t know how integers look like? This is an example: {}'
              .format(random.SystemRandom().randint(0, 0x4a)))
        print('Oh, and here is a random value from YOUR list... "{}" Maybe this is not an integer?'
              .format(arr[random.randint(0, 0x4a)]))
        return None

    input_hash = ''.join([data[i] for i in arr])

    # generate some random string of random length
    target_len = random.randint(0, 0x4a)
    random_numbers = [random.randint(0, 0x4a) for _ in range(target_len)]
    m = ''.join([chr(rnd) for rnd in random_numbers])

    h = SHA256.new(m.encode()).hexdigest()
    try:
        special_char = input_hash[0x3f]
        char_comp = [special_char == h[0x3f], h == input_hash[:0x40]] + \
                    [x == y for (x, y) in zip(outer_secret, input_hash[0x40:])]
    except IndexError:
        print('Something terrible happened. I know that you are responsible for this! Stop it!' +
              'But at least, I can tell you that some of your integers are too large...')
        return None

    if not all(char_comp):
        print('We don\'t take your stupid hash as an input...')
        print(input_hash)
        return None

    # yes, we're in
    with open('../flag.txt', 'rt') as flag:
        return flag.read().strip()


if __name__ == '__main__':
    with open('params.txt', 'rt') as p:
        secret, outer_secret = p.read().strip().split(',')

    initify = 1337 * int(binascii.hexlify(secret.encode()), 8*2)
    random.seed(initify)
    print('To access your secret vault, please enter the passkey! Of course, using commas.')

    for t in range(10):
        flag = process(input().strip())
        if flag is None:
            print('You have {} tries left.'.format(9-t))
        else:
            print('Here is the flag: {}'.format(flag))
            break
