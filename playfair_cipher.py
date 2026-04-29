#playfair cipher
import numpy as np
keyword= "playfair"
plaintext= "hello"

keyword= keyword.lower().replace("j","i")
plaintext= plaintext.lower().replace("j","i")
#remove duplicates in keyword
final_keyword=""

for letter in keyword:
    if letter not in final_keyword:
        final_keyword +=letter

#print(final_keyword)     
#Forming matrix 
matrix= [letter for letter in final_keyword]
alphabet= [chr(i) for i in range(97,123)]

for letter in alphabet:
    if letter =='j':
        continue
    elif letter not in matrix:
        matrix.append(letter)

matrix= np.array(matrix).reshape(5,5)
#print(matrix)

#pair plain text letter
plaintext= plaintext.replace(" ","")
plaintext_pair=[]
i=0
while i< len(plaintext)-1:
    #duplicates found
    if plaintext[i]==plaintext[i+1]:
        plaintext_pair.append(plaintext[i]+'x')
        i+=1
    #no duplicates
    else:
        plaintext_pair.append(plaintext[i]+plaintext[i+1])
        i +=2

if len(plaintext_pair)*2 < len(plaintext):
    plaintext_pair.append(plaintext[-1]+'x')
#print(plaintext_pair)

#Cipher text (Encryption)
ciphertext=""
for pair in plaintext_pair:
    pair_handled= False

    #same row
    for row in range(0,5):
        current_row= matrix[row,:]
        if pair[0] in current_row and pair[1] in current_row:
            first_letter_index= list(current_row).index(pair[0])
            second_letter_index=list(current_row).index(pair[1])
            ciphertext +=matrix[row,(first_letter_index +1)%5]
            ciphertext += matrix[row,(second_letter_index +1)%5]
            pair_handled=True
            break

    if pair_handled:
        continue
   
    #same col
    for col in range(0,5):
        current_col= matrix[:,col]
        if pair[0] in current_col and pair[1] in current_col:
            first_letter_index=list(current_col).index(pair[0])
            second_letter_index=list(current_col).index(pair[1])
            ciphertext += matrix[(first_letter_index +1)%5,col]
            ciphertext += matrix[(second_letter_index +1)%5,col]
            pair_handled =True
            break

    if pair_handled:
        continue

    #neither same row nor col
    first_letter_coord= np.where(matrix == pair[0])
    second_letter_coord= np.where(matrix == pair[1])
    #first letter replacement
    ciphertext += matrix[first_letter_coord[0][0],second_letter_coord[1][0]]
    #second leter replacement
    ciphertext += matrix[second_letter_coord[0][0],first_letter_coord[1][0]]

#decryption
decrpted_text=""
cipher_pairs= [ciphertext[i:i+2]for i in range(0,len(ciphertext),2)]

for pair in cipher_pairs:
    pair_handled=False

    #same row(shift left)
    for row in range(0,5):
        current_row=matrix[row,:]
        if pair[0] in current_row and pair[1] in current_row:
            first_letter_index= list(current_row).index(pair[0])
            second_letter_index= list(current_row).index(pair[1])
            decrpted_text += matrix[row,(first_letter_index-1)%5]
            decrpted_text += matrix[row,(second_letter_index-1)%5]
            pair_handled=True
            break
    if pair_handled:
        continue

    #same column(shift up)
    for col in range(0,5):
        current_col=matrix[:,col] 
        if pair[0] in current_col and pair[1] in current_col:
            first_letter_index= list(current_col).index(pair[0])
            second_letter_index= list(current_col).index(pair[1])
            decrpted_text += matrix[(first_letter_index-1)%5,col]
            decrpted_text += matrix[(second_letter_index-1)%5,col]
            pair_handled=True
            break
    if pair_handled:
        continue

    #neither same row nor col
    first_letter_coord= np.where(matrix == pair[0])
    second_letter_coord= np.where(matrix == pair[1])
    #first letter replacement
    decrpted_text += matrix[first_letter_coord[0][0],second_letter_coord[1][0]]
    #second leter replacement
    ciphertext += matrix[second_letter_coord[0][0],first_letter_coord[1][0]]


print(f"Plain text: {plaintext}")
print(f"Initial keyword: {keyword}")
print(f"Keyword: {final_keyword} ")
print(f"Cipher text: {ciphertext}")
print(f"Decrypted text: {decrpted_text}")
