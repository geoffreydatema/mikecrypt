import math

DATA = "11111111222222223333333344444444555555xzabc".encode("utf-8")
KEY = "mike"
BLOCK_SIZE = 8

def minihash(key):
    raw = ""
    sum = 0

    for c in key:
        raw += str(ord(c))
        sum += ord(c)

    scrambled = ""

    for i in range(len(raw)):
        scrambled += str(ord(raw[i]) * sum)

    return max(0, min(int(scrambled[-1]), 7))

def generate_blocks(data):
    blocks = []
    total_blocks = math.ceil(len(data) / BLOCK_SIZE)

    for block in range(total_blocks):
        blocks.append(data[block * BLOCK_SIZE:(block * BLOCK_SIZE) + BLOCK_SIZE])

    end_pad = BLOCK_SIZE - len(blocks[-1])
    blocks[-1] += bytes([end_pad]) * end_pad

    return blocks

def encrypt(data, key):
    blocks = generate_blocks(data)
    offset = minihash(key)

    print(blocks)
    print(offset)

def main():
    encrypted_data = encrypt(DATA, KEY)

    # print(DATA)
    # print(encrypted_data)

if __name__ == "__main__":
    main()
