string1=input()

s1=string1.lower()
s=list(s1.split())
print(s[0])
i=0
c=0
w=" "
while i<=len(s):
    count=s.count("s[i]")
    if count>c:
        c=count
        w=s[i]
    i=i+1
print(w)


    