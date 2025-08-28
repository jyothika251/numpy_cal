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


#WAPFBR create a clss phone #
# create 8 attributes#
# create 3 objects and display the information 


class phone:
    brand=None
    name=None
    price=None
    RAM=None
    storage=None
    color=None
    gen=None

    def initilize(self,d1,d2,d3,d4,d5,d6,d7):
        self.brand=d1
        self.model=d2
        self.price=d3
        self.RAM=d4
        self.storage=d5
        self.color=d6
        self.gen=d7

    def display(self):
        print(self.brand,self.model,self.price,self.RAM,self.storage,self.color,self.gen)
p1=phone()
p2=phone()
p3=phone()

phone.initilize(p1,"vivo","J210",30000,"6g","64gb","black","4 gen")
p1.display()

phone.initilize(p2,"Redmi","J310",40000,"8g","124gb","purple","5 gen")
p2.display()

p3.initilize("oppo","R510",50000,"8g","1256gb","blue","6 gen")
p3.display()