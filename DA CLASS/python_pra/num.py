import numpy as np

def arithmetic(array1,array2):
    try:
        sum=array1+array2
        sub=array1-array2
        mul=array1*array2
        div=array1/array2
        mod=array1%array2
        print(f"Addition: {sum}")
        print(f"Supraction: {sub}")
        print(f"Multiplication: {mul}")
        print(f"Divition: {div}")
        print(f"Modulo: {mod}")

    except Exception as e:
        print("invalid:",e)


def statisitcal(arr):
    try:
        shape=arr.shape
        size=arr.size
        print("Product",np.prod(arr))
        print("minmum",np.min(arr))
        print("Maximum",np.max(arr))
        print("Mean",np.mean(arr))
        print(f"shape {shape}")
        print(f"size {size}")
        print("Sum",np.sum(arr))
        print("Standard diviation",np.std(arr))
        print("Data type",arr.dtype)

    except Exception as e:
        print("invalid:",e)

def arraymanipulation(ar):
    try:
        print("reverse array",np.sort(ar)[::-1])
        print("unique",np.unique(ar))
        # print("Reshaping",np.reshape(ar))
        print("sorting",np.sort(ar))
        print("Accessing 1st element",ar[0])
        print("Accessing last element",ar[-1])

    except Exception as e:
        print("invalid:",e)
   
def start():
    while True:
        print("1=> Arithmetic")
        print("2=> Statistical")
        print("3=> Array manipulation")
        print("4=> Exit")
         
        try:
            a=int(input("Enter a number(1-4):  "))
            if a==1:
                array1=np.array(list(map(int,input("Enter the 1st number").split())))
                array2=np.array(list(map(int,input("Enter the 2nd number").split())))
                arithmetic(array1,array2)
            elif a==2:
                arr=np.array(list(map(int,input("Enter array stat the number").split())))
                statisitcal(arr)
            elif a==3:
                ar=np.array(list(map(int,input("Enter array the number").split())))
                arraymanipulation(ar)
            elif a==4:
                print("exit")
            else:
                print("over")
                break
        except Exception as e:
            print("invalid:",e)
start()
            

    
