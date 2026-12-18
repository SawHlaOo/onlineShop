

# Getter is used to take data 

# Setter is to modify the attribute's value

class Product:
    def __init__(self,price):
        self.__price=price


    #Getter
    @property  
    def price(self):
        return self.__price

    #Setter
    @price.setter
    def price(self,new_price):
        if new_price > 0:
            self.__price=new_price
        else:
            print("Invalid price!")


product1=Product(1000)

# print(product1.get_price()) #1000
print(product1.price)

# product1.set_price(-15000)
product1.price=-150000


print(product1.price)
 #15000


class Product:
    def __init__(self,price):
        self.__price=price

    def Hello():
        print("Hello bro")
