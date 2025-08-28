#last charcter occurence in a string

# st=input("st:")
# ch=input("ch:")
# i=len(st)-1
# while i<len(st):
#     ch1=st[i]
#     if ch1==ch:
#         print(f"{ch} at {ch1} is present last")
#         break
#     i+=1


# maximum occurring charcter in a string

# st=input("st:")
# i=0
# c=0
# while i<len(st):
#     ch=st[i]
#     j=0
#     count=0
#     while j < len(st):
#         ch1=st[j]
#         if ch==ch1:
#             count+=1
#         j+=1
#     if count<0:
#         c=count
#         ch2=ch
#     i+=1
# print(f"{ch}---->  {count}")


st=input("st:")
i=0
c=1
while i<len(st):
    ch=st[i]
    j=0
    count=0
    while j < len(st):
        ch1=st[j]
        if ch==ch1:
            count+=1
        j+=1
    if count<1:
        c=count
        ch2=ch
    i+=1
print(f"{ch}---->  {count}")