#RSA 
import math
# kEY Generation
def generate_keys(p,q):
    n= p*q
    phi= (p-1)*(q-1)
    e= 65537
    if math.gcd(e,phi) !=1:
        e= 3
        while math.gcd(e,phi) !=1:
            e +=2

    d= pow (e, -1, phi)
    return (e,n),(d,n)

#Block size
def get_block_size(n):
    #block < n
    k=1
    while (256 **k) <n:
        k += 1
    return k-1
#Encryption
def encrypt(public_key, plaintext):
    e, n = public_key
    block_size = get_block_size(n)
    byte_data = plaintext.encode('utf-8')
    blocks = []
    #Split into blocks
    for i in range (0, len(byte_data), block_size):
        block = byte_data[i : i + block_size]
        #Convert bytes to integer
        m= int.from_bytes(block, byteorder='big')
        #encrypt
        c= pow (m,e,n)
        blocks.append(c)
    return blocks
#Decryption
def decrypt(private_key, ciphertext):
    d,n = private_key
    block_size= get_block_size(n)
    decrypted_bytes= b''
    for c in ciphertext:
        #Decrypt
        m= pow(c,d,n)
        #Convert integer to bytes
        block = m.to_bytes(block_size, byteorder= 'big')
        decrypted_bytes += block
    return decrypted_bytes.rstrip(b'\x00').decode('utf-8')

# Examples
p,q = 61, 53
public, private=  generate_keys(p,q)
msg= "Hello RSA Block"
encrypted = encrypt(public,msg)
decrypted = decrypt(private,encrypted)
print("Public Key : ", public)
print("Private Key : ", private)
print("Original : ",msg)
print("Encrypted: ",encrypted)
print("Decrypted: ", decrypted) 