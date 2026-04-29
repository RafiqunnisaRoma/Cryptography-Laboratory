#caeser cipher
def encryption(text, key):
    result= ""
    for ch in text:
        if ch.isalpha():
         start= ord('A') if ch.isupper() else ord('a')
         shifted= (ord(ch) - start + key) % 26 + start
         result += chr(shifted)

        else:
           result += text
    return result

def decryption(cipher,key):
   return encryption(cipher,-key)

What_to_do= input("Enter 'encrypt' for encrypt or 'decrypt' for decryption:  ")
text= input("Enter the message : ")
shift_key= int(input("Enter the shift key: "))

if What_to_do =='encrypt':
    cipher= encryption(text,shift_key)
    print("Cipher text: ",cipher)
elif What_to_do == 'decrypt':
    plain_text= decryption(text,shift_key)
    print("Decrypt plain text: ",plain_text)