def generate_matrix(key):
    key = key.lower().replace('j','i')
    result=[]
    for ch in key:
        if ch not in result and ch.isalpha():
            result.append(ch)

    for ch in "abcdefghiklmnopqrstuvwxyz":
        if ch not in result:
            result.append(ch)

    matrix= [result[i:i+5] for i in range(0,25,5)]
    return matrix

def show_matrix(matrix):
    print("\nPlayfair Matrix: ")
    for row in matrix:
        print(row)

def find_position(matrix,ch):
    for i in range (5):
        for j in range (5):
            if matrix[i][j] == ch:
                return i, j

def prepare_pairtext(text):
    text= text.lower().replace('j','i').replace(' ','')
    pairs= []
    i=0
    while i< len(text):
        a= text[i]

        if i+1 < len(text):
            b= text[i+1]
            if a == b:
                pairs.append(a+'x')
                i += 1
            else:
                pairs.append(a+b)
                i += 2
        
        else:
            pairs.append(a+'x')
            i += 1
    return pairs

def encrypt(matrix, plaintext):
    pairs=prepare_pairtext(plaintext)
    cipher= ""
    for pair in pairs:
        r1,c1 = find_position(matrix,pair[0])
        r2,c2 = find_position(matrix,pair[1])

        if r1==r2:
            cipher += matrix[r1][(c1+1)%5]
            cipher += matrix[r2][(c2+1)%5]
        
        elif c1==c2:
            cipher += matrix[(r1+1)%5][c1]
            cipher += matrix[(r2+1)%5][c2]

        else:
            cipher += matrix[r1][c2]
            cipher += matrix[r2][c1]
    return cipher

def decrypt(matrix,ciphertext):
    pairs= [ciphertext[i:i+2] for i in range(0,len(ciphertext),2)]
    text=""
    for pair in pairs:
        r1,c1 = find_position(matrix,pair[0])
        r2,c2 = find_position(matrix,pair[1])

        if r1==r2:
            text += matrix[r1][(c1-1)%5]
            text += matrix[r2][(c2-1)%5]
        elif c1==c2:
            text += matrix[(r1-1)%5][c1]
            text += matrix[(r2-1)%5][c2]

        else:
            text += matrix[r1][c2]
            text += matrix[r2][c1]
            
    return text


key= "playfair"
plaintext= "hello"
matrix= generate_matrix(key)
show_matrix(matrix)
ciphertext= encrypt(matrix,plaintext)
decrypted= decrypt(matrix,ciphertext)

print("\nPlain Text: ",plaintext)
print("Keyword: ",key)
print("Cipher Text: ",ciphertext)
print("Decrypted: ",decrypted)