# l=[21,58,35,42,9]
# i=0
# while i<len(l):
#     j=0
#     while j<len(l)-1-i:
#         ele1=l[i]
#         ele2=l[i+1]
#         if ele1>ele2:
#             l[i]=ele2
#             l[i+1]=ele1
#         j+=1
#     print(l)
#     i+=1

l=[21,58,35,42,9]
i=0
while i<len(l):
    j=0
    while j<len(l)-1-i:
        if(l[j]>l[j+1]):
            temp=l[j]
            l[j]=l[j+1]
            l[j+1]=temp
        j+=1
    i+=1
print(l)
        