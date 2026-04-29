#rail frence cipher
def encrypt(text, rails):
    fence= ['' for i in range (rails)]
    row, step= 0,1
    for ch in text:
        fence[row] += ch
        if row == 0:
            step= 1
        elif row == rails-1:
            step=-1
        row += step
    return ''.join (fence)

def decrypt(cipher, rails):
    pattern=[]
    row,step= 0,1
    #zigzag
    for i in range(len(cipher)):
        pattern.append(row)
        if row == 0:
            step=1
        elif row== rails-1:
            step=-1
        row += step

    #Count letters per rails
    count= [pattern.count(i) for i in range(rails)]
    #Split cipher into rails
    rails_text=[]
    k=0
    for c in count:
        rails_text.append(list(cipher[k:k+c]))
        k += c
    #recover plaintext 
    text=""
    for p in pattern:
        text += rails_text[p].pop(0)
    return text


text= "HELLO WORLD"
key= 3
cipher= encrypt(text, key)
plain= decrypt(cipher, key)
print(f"Encrypted: {cipher}")
print(f"Decrypted: {plain}")