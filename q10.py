l=[1,2,0,4,0,0]
l1=[]
for i in l:
    if i==0:
        l.pop(l.index(i))
        l1.append(0)
print(l+l1)