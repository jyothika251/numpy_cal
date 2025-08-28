# s="hello  good  morning"
# n=0
# for ch in s:
#     n+=1
# words=[["" for j in range (20)] for i in range (10)]
# word_index=0
# char_index=0
# i=0
# while i<n:
#     if s[i] !=" ":
#         words[word_index][char_index]=s[i]
#         char_index+=1
#     else:
#         word_index+=1
#         char_index!=0
#         char_index=0

        
#     i+=1
# if char_index+=0:
#     word_index+=1
# while i>=0:
#     j=0
#     while words[j][i] !=0:
#         print(words[j][i], end="")
#         print(f"Trying to access words[{j}][{i}]")

#         j+=1
#     print()
# i=word_index-1
# while i>=0:
#     j=0
#     while words[i][j] !="":
#         j+=1
#     j-=1
#     while j>=0:
#         print(words[i][j], end="")
#         j-=1
#     print("", end="")
#     i-=1


# n=int(input("n:"))
# m=int(input("m:"))
# num=n
# while n>0:
#     sq=n*n
#     s=0
#     while sq>0:
#         digit=sq%10
#         s=s+digit
#         sq//=n
#     if s==num:
#         print("neon number")
#     else:
#         print("not neon number")
#     break


# try:
#     file=open("demo.txt",'w')
#     data="hello nithya"
#     file.write(data)
#     file.write('\n')
#     file.write("today is weekend")
#     text_data={
#          "The sun rises in the east.",
#         "C# is a powerful programming language.",
#         "She enjoys painting in her free time.",
#         "Today is a beautiful day.",
#         "Learning to code is fun and rewarding."
#     }
#     for i in text_data:
#         file.write(i)
#         file.write("\n")
#     print("data is written")
#     file.close()
# except Exception as e:
#     print(e)



# try:
#     file=open('demo.txt','r')
#     # data=file.read()
#     # print(data)
#     # data1=file.read(6)
#     # print(data1)
#     # data2=file.readline()
#     # print(data2)
#     data3=file.readlines()
#     print(data3)
# except Exception as e:
#     print(e)


# try:
#     file=open('demo.txt','a')
#     data=file.write("sandy madu")
#     print(data)
# except Exception as e:
#     print(e)

# try:
#     with open('demo.txt','w+') as file:
#         print(file.tell())
#         file.write("Hello Good Morning")
#         print(file.tell())
#         file.seek(6)
#         data=file.read()
#         print("--------------")
#         print(data)
# except Exception as e:
#     print()


# try:
#     with open('demo.txt','r+') as file:
#         print(file.tell())
#         data=file.read()
#         file.seek(0)
#         data=file.write("Hii, ")
#         print(data)
# except Exception as e:
#     print(e)
  


# names=["begaluru","mumbai","hyderbad"]

# #upper case
# upp_names=[name.upper() for name in names]
# print(upp_names)

# #lower case
# low_names=[name.lower() for name in names]
# print(low_names)

# #title
# title_names=[name.title() for name in names]
# print(title_names)

# #reverse each word
# rev_names=[name [::-1] for name in names ]
# print(rev_names)

# #reverse each word with list
# rev_names_list=[name [::-1] for name in names[::-1] ]
# print(rev_names_list)

# d={id:101}
# j=[]
# [j]=d
# print(j)


# l=str()
# j=['hello','hiii']
# l=[j]
# print(l)

# print(list("hello"))

# print(range(10))
import numpy as np
# a=np.arange(5,10-1,1)
# print(a)

#1D
# a=np.array([1,2,3,4,5,6,7,8])
# print(a.ndim)
# print(a)
# print()

#2D
# a=np.array([[1,2,10],[3,4,11],[5,6,13],[7,8,14]])
# # print(a.shape)
# a=np.arange(5,10-1,1,a.size)
# # print(a.size)
# print(a)
# print()

# #3D
# a=np.array([[[10,20,30],[40,50,60],[70,80,90]]])
# # print(a.dtype)
# # print(a.reshape(-1))
# # print(a)
# # print()

# a=np.linspace(1,20,500,dtype=int)        
# for num in np.unique(a):
#     num=int(num)
#     dict={num,np.count_nonzero(a==num)}
#     print(dict)

# while 0:
#     print("hii")
#     break

# np.random.randn(500)
# print()


# create a 2*5 array with random int b/w 10 and 99np.array(())
# n=np.random.randint(10,99,size=(2,5))
# print(n)
# print()

# # create an array of banglore temperatures for february 2025(28 days) with 4 week 7 days
# n1=np.random.randint(20,35,size=(4,7))
# print(n1)
# print()

# # create a marks dataset for 10 student with 5 subjects 
# print(np.random.randint(35,100,size=(5,10)))

total=291
rcb=152
mi=139
if rcb>=total:
    a=rcb//20
    print(f"RCB SCORE: {rcb} (Rate: {a})")
elif mi>=total:
    b=mi//20
    print(f"MI SCORE: {mi} (Rate: {b})")






    


    




