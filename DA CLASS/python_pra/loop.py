# sum=0
# n1=1
# n2=int(input("n2:"))
# while n1<=n2:
#     sum=sum+n1
#     n1+=1
#     print(sum)

# n1=1
# n2=int(input("n1:"))
# prod=1
# while n1<=n2:
#     prod=prod*n1
#     n1+=1
#     print(prod)


# sum=0
# n1=int(input("n1:"))
# while n1>0:
#     digit=n1%10
#     n2=1
#     while n2<=digit:
#         sum=sum+n2
#         n2+=1

#     n1=n1//10
# print(n2)
   

# fact=1                                                                                                                                       
# n=int(input("n:"))
# while n>0:
#     start=1
#     digit=n%10
#     while start<=digit:
#         fact=fact*start
#         start+=1
#         print(fact)
#     n=n//10


# count=0
# start=1
# n=int(input("n:"))
# while n>0:
#     digit=n%10
#     count+=1
#     n=n//10
# print(count)

# count=0
# n=int(input("n:"))
# n1=n
# n2=n
# sum=0
# while n>0:
#     count+=1
#     n=n//10
#     print(count)
# while n1>0:
#        digit=n1%10
#        s=digit**count
#        sum=sum+s
#        n1=n1//10
# print(sum)
# if n2==sum:
#     print(f"Armstrong number {n2}")
# else:
#     print(f"is not Armstrong number {n2}")
      



# def FactorialOfNum(num):
#     fact=1
#     start=1
#     while start<=num:
#         fact*=start
#         start+=1
#     print(fact)
# FactorialOfNum(6)
# FactorialOfNum(5)


# n=int(input("n:"))
# j=0
# while n>0:
#     digit=n%10
#     j=j*10+digit
#     n=n//10
# print(j)


# n=int(input("n:"))
# i=0
# while n>0:
#      digit=n%10
#      if digit %2!=0:
#           i=i*10+digit
#      n=n//10
# print(i)


n=int(input("n:"))
sq=n*n
s=0
while sq>0:
   digit=sq%10
   s=s+digit
   sq=sq//10
if s==n:
    print(f"noen number is{s}")
else:
    print(f"is not a neon number {s}")


    


