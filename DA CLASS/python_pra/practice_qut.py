# n=int(input("n:"))
# sum=0
# while n>0:
#     digit=n%10
#     sum=sum*10+digit
#     n=n//10
# r=0
# while sum>0:
#     digit=sum%10
#     r=r*10+digit
#     sum=sum//10
# print(r)


# num=int(input("num:"))
# min=num%10
# while num>0:
#     digit=num%10
#     if digit<min:
#         min=digit
#     num=num//10
# print(min)

# n=int(input("n:"))
# sum=0
# while n>0:
#     digit=n%10
#     sum=sum+digit
#     n=n//10
# if n==0 and sum>0 :
#      n=sum
#      sum=0
# print(sum)

num=int(input("num:"))
sum=0
while num>0:
    digit=num%10
    sum+=digit**2
    num=num//10
    if(num==0):
        if num==1:
            print("happy")
        elif num==4:
            print("unhappy")
        else:
            num=sum
            sum=0
