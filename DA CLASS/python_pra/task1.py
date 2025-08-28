# given string is 'hello world'
#o/p remove vowels 
#o/p extract vowels

# st='hello world'
# index=0
# while index<len(st):
#     ch=st[index]
#     if ch not in 'AEIOUaeiou':
#         print(ch,end="")
#     index+=1
#     i=0
# while i<len(st):
#     ch1=st[i]
#     if ch1 in 'AEIOUaeiou':
#         print(ch1,end="")
#     i+=1/



#extract vowels,consonants,digits and special cha

# st='12hello3 4world4'
# index=0
# conso=''
# vowels=''
# digit=''
# while index<len(st):
#     ch=st[index]
#     if ch>='A' and ch<='Z' or ch>='a' and ch<='z':
#         if ch not in 'AEIOUaeiou':
#             conso+=ch
#         else:
#             vowels+=ch
#     elif ch>='0' and ch<='9':
#         digit+=ch
#     index+=1
# print(conso)
# print(vowels)
# print(digit)


#same like above quation but additional ectract special charcter

# st='(*12hello3$ $4#world4*)'
# index=0
# conso=''
# vowels=''
# digit=''
# splchar=''
# while index<len(st):
#     ch=st[index]
#     if ch>='A' and ch<='Z' or ch>='a' and ch<='z':
#         if ch not in 'AEIOUaeiou':
#             conso+=ch
#         else:
#             vowels+=ch
#     elif ch>='0' and ch<='9':
#         digit+=ch
#     else:
#         splchar+=ch
#     index+=1

# print(conso)
# print(vowels)
# print(digit)
# print(splchar)


# reverse the string 

# st='(*12hello3$ $4#world4*)'
# index=0
# conso=''
# vowels=''
# digit=''
# splchar=''
# while index<len(st):
#     ch=st[index]
#     if ch>='A' and ch<='Z' or ch>='a' and ch<='z':
#         if ch not in 'AEIOUaeiou':
#             conso=ch+conso
#         else:
#             vowels=ch+vowels
#     elif ch>='0' and ch<='9':
#         digit=ch+digit
#     else:
#         splchar=ch+splchar
#     index+=1


# print(f"{splchar},{digit},{vowels},{conso}")

# st='(*12hello3$ $4#world4*)'
# index=0
# conso=''
# vowels=''
# digit=''
# splchar=''
# while index<len(st):
#     ch=st[index]
#     if ch>='A' and ch<='Z' or ch>='a' and ch<='z':
#         if ch not in 'AEIOUaeiou':
#             conso+=ch
#         else:
#             vowels+=ch
#     elif ch>='0' and ch<='9':
#         digit+=ch
#     else:
#         splchar+=ch
#     index+=1


# print(f"{conso},{vowels},{digit},{splchar}")


# Q10
# st='(*12hello3$ $4#world4*)'
# index=0
# conso=''
# vowels=''
# digit=''
# splchar=''
# while index<len(st):
#     ch=st[index]
#     if ch>='A' and ch<='Z' or ch>='a' and ch<='z':
#         if ch not in 'AEIOUaeiou':
#             conso+=ch
#         else:
#             vowels+=ch
#     elif ch>='0' and ch<='9':
#         digit=ch+digit
#     else:
#         splchar=ch+splchar
#     index+=1
# print(f"{conso},{splchar},{vowels},{digit}")


# Q11

# st='(*12hello3$ $4#world4*)'
# index=0
# conso=''
# vowels=''
# digit=''
# splchar=''
# while index<len(st):
#     ch=st[index]
#     if ch>='A' and ch<='Z' or ch>='a' and ch<='z':
#         if ch not in 'AEIOUaeiou':
#             conso=ch+conso
#         else:
#             vowels=ch+vowels
#     elif ch>='0' and ch<='9':
#         digit=ch+digit
#     else:
#         splchar=ch+splchar
#     index+=1
# print(f"{conso}{splchar}{vowels}{digit}")

# Q12

# st='HELLOWORLD'
# st=st.lower()
# res=''
# index=0
# while index<len(st):
#     ch=st[index]
#     if ch>='A' and ch<='Z' or ch>='a' and ch<='z':
#         if ch in 'AIOUaiou':
#             res+='*'
#         elif ch in 'Ee':
#             res+='$'
#         else:
#             res=res+ch
#     index+=1
# print(res)


# Q13 Given the string '123HELLOWORLD456' , remove vowels and return digits first 
#o/p 'hllwrld21' (assumes digit reversed at end)

# st='123HELLOWORLD456'
# st=st.lower()
# index=0
# vowels=''
# digit=''
# while index<len(st):
#     ch=st[index]
#     if ch>='A' and ch<='Z' or ch>='a' and ch<='z' or ch>='0' and ch<='9' :
#         if ch not in 'AEIOUaeiou':
#             vowels+=ch
#     elif ch in '12':
#         digit=ch+digit
#     index+=1
# print(f"{vowels}{digit}")

# st='banana'
# i=0
# while i<len(st):
#     ch=st[i]
#     j=0
#     count=0
#     while j<len(st):
#         ch1=st[j]
#         if ch==ch1:
#             count+=1
#         j+=1
#     print(f"{ch} {count}")
#     i+=1


# st='banana'
# st2=st
# res=''
# i=0
# while i<len(st):
#     ch=st[i]
#     if ch not in res:
#         res=res+ch
#     i+=1
# j=0
# while j<len(st2):
#     ch1=st2[j]
#     k=0
#     count=0
#     while k<len(st2):
#         ch2=st2[k]
#         if ch==ch1:
#             count+=1
#         k+=1
#     print(ch,count)
#     j+=1

# str='banana'
# i=0
# str2=str
# ss=''
# while i<len(str):
#     ch=str[i]
#     if ch not in ss:
#         ss=ss+ch
#     i+=1

# j=0
# while j<len(ss):
#     ch1=ss[j]
#     k=0
#     count=0
#     while k<len(str2):
#         ch2=str2[k]
#         if ch1==ch2:
#             count+=1
#         k+=1
#     print(f"{ch1}=>{count}")
#     j+=1



# class movies:
#     name=None
#     dir=None

#     def initilize(self,d1,d2):
#         self.name=d1
#         self.dir=d2
    
#     def display(self):
#         print(self.name,self.dir)

# m1=movies()
# m2=movies()
# m3=movies()

# m1.initilize("Hii nana","joo")
# m1.display()

# movies.initilize(m2,"dada","sandy madu")
# m2.display()

# movies.initilize(m3,"good night","nithya")
# m3.display()