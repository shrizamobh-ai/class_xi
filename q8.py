l=[10,20,30,40,55]
sum=0
for i in l:
    sum+=i
print(f"sum of the elements of the list is {sum}") 

print(f"average of the elements of the list is{sum/len(l)} ")

high=l[0]
second_high=l[0]
for i in range(0,len(l)):
    if l[i]>high:
        second_high=high
        high=l[i]
print(f"second highest number is{second_high}")
print(f"highest number is{high}")

low=l[0]
for i in range(0,len(l)):
    if l[i]<low:
        low=l[i]
print(f"lowest number is{low}")

