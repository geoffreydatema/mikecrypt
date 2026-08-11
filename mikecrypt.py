import math

DATA = "this is a very secret message!!!"
KEY = "fhdjksl"
BLOCK_SIZE = 8

def hashset(key):

    if len(key) < 1:
        return
    
    raw = ""
    sum = 0

    for c in key:
        raw += str(ord(c))
        sum += ord(c)

    scrambled = ""
    
    for i in range(len(raw)):
        scrambled += str(ord(raw[i]) * sum)
    
    while len(scrambled) < 8:
        scrambled += scrambled
    
    return (
        int(scrambled[-1]) % 8,
        int(scrambled[-2]) % 8,
        int(scrambled[-3]) % 8,
        int(scrambled[-4]) % 8,
        int(scrambled[-5]) % 8,
        int(scrambled[-6]) % 8,
        int(scrambled[-7]) % 8,
        int(scrambled[-8]) % 8
    )

def scramble(block, hashset):
    scrambled = bytearray(8)
    for i in range(BLOCK_SIZE):
        scrambled[i] = block[i] ^ (hashset[i])
    return scrambled

def generate_blocks(data):
    blocks = []
    total_blocks = math.ceil(len(data) / BLOCK_SIZE)

    for block in range(total_blocks):
        blocks.append(data[block * BLOCK_SIZE:(block * BLOCK_SIZE) + BLOCK_SIZE])

    end_pad = BLOCK_SIZE - len(blocks[-1])

    if end_pad == 0:
        blocks.append(bytearray(8))
    else:
        blocks[-1] += bytes([end_pad]) * end_pad

    return blocks

def encrypt(raw_data, key):
    data = bytearray(raw_data.encode("utf-8"))

    fun_numbers = hashset(key)
    blocks = generate_blocks(data)
    scrambled_blocks = []

    for i in range(len(blocks)):
        scrambled_blocks.append(scramble(blocks[i], fun_numbers))

    all_bytes = b"".join(scrambled_blocks)
    # convert to base92 here
        
    print(fun_numbers)
    print(blocks)
    print(scrambled_blocks)
    

def main():
    encrypted_data = encrypt(DATA, KEY)

    # print(DATA)
    # print(encrypted_data)

if __name__ == "__main__":
    main()
