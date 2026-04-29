import math
p= 61
q= 53
n= p*q
phi= (p-1) * (q-1)
#public key e private key d
e= 65537
if math.gcd(e,phi) !=1:
    e= 17

d= pow(e,-1,phi)
public_key= (e,n)
private_key= (d,n)

def encrypt(message,public_key):
    cipher=[]
    e,n= public_key
    for ch in message:
        m= ord(ch)
        C= pow(m,e,n)
        cipher.append(C)
    
    return cipher

def decrypt(cipher, private_key):
    plain_text=""
    d,n = private_key
    for c in cipher:
        m= pow(c,d,n)
        plain_text += chr(m)
    return plain_text

message= "HELLO"
cipher = encrypt(message,public_key)
text= decrypt(cipher,private_key)

print('Public key, (e,n): ',public_key)
print('Private key, (d,n): ',private_key)
print('Original : ',message)
print('Encrypted : ',cipher)
print('Decryptrd : ',text)
