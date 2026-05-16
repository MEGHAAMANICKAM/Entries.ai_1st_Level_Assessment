string=input()
lower1=list(string.lower())
print(lower1)
lower=[]

for i in range(len(lower1)):
    if i!=' ' or i!=",":
        lower.append("lower1[i]")
        

if lower==lower[::-1]:
    print("True")
else:
    print("False")