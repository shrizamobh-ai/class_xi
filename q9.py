l=[10,7,2,8,1]
key=9
for i in range(0,len(l)):
    e=key-l[i]
    if e in l:
        print(i,l.index(e))
        break