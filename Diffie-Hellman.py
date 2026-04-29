#Diffie-Hellman Key Exchange using Python 
import random
#import secrets
# 1. Public parameters
#Prime number shared publicly
p = 23
#Generator Primitive root modulo p
g= 5
#2. Private key
alice_private= random.randint(2,p-2)
#alice_private= secrets.randbelow(P-2) + 2
bob_private= random.randint(2,p-2)
#3. Public keys = (g^private_key) mod p
alice_public= pow(g,alice_private,p)
bob_public= pow(g, bob_private,p)
print("Alice private key: ",alice_private)
print("Bob private key: ",bob_private)
print("Alice public key : ",alice_public)
print("Bob public key : ",bob_public)
#4. Shared keys
alice_shared_secret= pow(bob_public, alice_private,p)
bob_shared_secret= pow(alice_public, bob_private, p)
print("Shared Secret (Alice) : ",alice_shared_secret)
print("Shared Secret (Bob) : ",bob_shared_secret)
#5. Verification
assert alice_shared_secret == bob_shared_secret
print("Key exchange successful! Shared secret matches. ")

#help(random.randint)
#print(random.randint.__doc__)