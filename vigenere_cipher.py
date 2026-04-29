# Vigenere Cipher
# Key Generation
def Generate_key(msg, key):
    key= list(key)
    if len(msg)== len(key):
        return key
    else:
        for i in range(len(msg) - len (key)):
            key.append(key[i % len(key)])
    return "".join(key)

# Encrypt message
def encrypt_vigenere(msg, key):
    encrypted_text= []
    key= Generate_key(msg,key)
    for i in range (len(msg)):
        char= msg[i]
        if char.isupper():
            encrypted_char= chr((ord(char)+ ord(key[i])- 2*ord ('A')) % 26 + ord('A'))
        elif char.islower():
            encrypted_char= chr((ord(char)+ ord(key[i])- 2*ord ('a')) % 26 + ord('a'))
        else:
            encrypted_char= char
        encrypted_text.append(encrypted_char)
    return "".join(encrypted_text)


# Decrypt message
def decrypt_vigenere(msg, key):
    decrypted_text= []
    key= Generate_key(msg,key)
    for i in range (len(msg)):
        char= msg[i]
        if char.isupper():
            decrypted_char= chr((ord(char)- ord(key[i])+26) % 26 + ord('A'))
        elif char.islower():
            decrypted_char= chr((ord(char)- ord(key[i])+26) % 26 + ord('a'))
        else:
            decrypted_char= char
        decrypted_text.append(decrypted_char)
    return "".join(decrypted_text)
# main program
text= "HEllO"
key= "KEY"
encrypt_msg= encrypt_vigenere(text,key)
print(f"Encrypted Text: {encrypt_msg}")
decrypt_msg= decrypt_vigenere(encrypt_msg,key)
print(f"Decrypted Text : {decrypt_msg}")

