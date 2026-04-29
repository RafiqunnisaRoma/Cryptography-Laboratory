def  premitive_root(p):
    roots=[]
    for g in range(2, p):
        generated=set()
        for k in range(1, p):
            generated.add(pow(g,k,p))
        if len(generated)== p-1:
            roots.append(g)
    return roots

print(premitive_root(23))

import random
p=23

g=int(input("enter any primitive root: "))
a_pr= random.randint(2,p-2)
b_pr= random.randint(2,p-2)
a_p=pow(g,a_pr,p)
b_p=pow(g,b_pr,p)
a_key=pow(b_p,a_pr,p)
b_key= pow(a_p,b_pr,p)
print(a_key)
print(b_key)
assert a_key==b_key
print("Key exchange sussessful")
