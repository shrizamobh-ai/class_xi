l=[10,27,33,42]
ele=int(input("enter your element_no::"))
found=False
for i in range(0,len(l)):
    if l[i]==ele:
        print(f"the position of {ele} is {i+1}")
        found=True
        break
if found==False:
    print(f"{ele} not found")
