import numpy as np
def text_to_num(text):
    return [ord(i)-65 for i in text]

def num_to_text(nums):
    return '' .join(chr(i+65) for i in nums)

#ModularInverse
def mod_inverse(a):
    a= a% 26
    for i in range(1,26):
        if (a*i) % 26 == 1:
            return i
    return None

#Inverse of key matrix mod 26
def inverse_key (K):
    det= int(round(np.linalg.det(K)))
    det_inverse= mod_inverse(det)
    if det_inverse is None:
        print("Key matrix not invertible!")
        exit()

    adj=  np.round(det*np.linalg.inv(K)).astype(int)
    return (det_inverse*adj) %26

#encrypt
def encrypt(text,K):
    text= text.upper().replace(" ","")
    n= len(K)
    
    while len(text)%n !=0:
        text += 'X'
        
    nums= text_to_num(text)
    cipher= ""
    #C= K*P mod 26
    for i in range(0,len(nums),n):
        block= np.array(nums[i:i+n])
        c= np.dot(K,block) %26
        cipher +=num_to_text(c)
    return cipher

#decrypt
def decrypt(cipher,K):
    k_inv= inverse_key(K)
    nums= text_to_num(cipher)
    n= len(K)
    text= ""

    for i in range (0,len(nums),n):
        block= np.array(nums[i:i+n])
        p= np.dot(k_inv,block) %26
        text += num_to_text(p)

    return text

n= int(input("Enter matrix size (2 or 3): "))
print("Enter key matrix: ")
K=  np.array([list(map(int,input().split())) for i in range (n)])
text= input("Enter plain text: ")
cipher= encrypt(text,K)
decrypted= decrypt(cipher,K)
print("\nEncrypted Text: ",cipher)
print("Decrypted text: ",decrypted)

