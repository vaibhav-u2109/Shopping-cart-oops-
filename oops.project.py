class Shoppingcart:
    def __init__(self):
        self.cart=[]
    def add_product(self):
        while True:
            id=input("enter product id:")
            name=input("enter product name:")
            price=int(input("enter product price:"))
            if price<1: #for reject negative pricing
               new_price=int(input(("enter price again its negative price")))
               price=new_price # assigning new_price to price
               product={ # for adding price in the product
                "id":id,
                "name":name,
                "price":price
            }
            else:
             product={
                "id":id,
                "name":name,
                "price":price
            }
            self.cart.append(product) #add all product in self.cart[]
            stop=input("press enter key to add more or press 's' to stop")
            if stop=="s":
               break
            print("product added sucessfully")
    def view_cart(self):
        if len(self.cart)==0: #if cart have no items
            print("cart is empty")
        else:
         for product in self.cart: #excessing every produt in a cart
            print("name=",product["name"])
            print("id=",product["id"])
            print("price=",product["price"])
            print("--------------")
    def remove_product(self):
       if len(self.cart)==0:
          print("no product in cart")
       else:
          id=input("enter product id")
          for product in self.cart:
             if id==product["id"]:
                self.cart.remove(product)
                print("product removed sucessfully")
                break
          else:
                print("product not found")
    def search_product(self):
        if len(self.cart)==0:
            print("cart is empty")
        else:
            id=input("enter product id")
            for product in self.cart:
             if id==product["id"]:
                print(product)
                break
            else:
               print("product not found")
    def total_product(self):
       print(len(self.cart))

    def total(self):
       if len(self.cart)==0:
            print("cart is empty")
       else:
          total=0
          for product in self.cart:
             total+=product["price"]
             #for getting 10% discount
          if total>=5000:
                total=total-(total*10)/100
                print("you got '10%' discount 😍")
                print("Total bill=",total)
          else:
             print("Total bill=",total)
    def checkout(self):
       name=input("whats your name sir?😊=")#asking user for hihs name for diplay it on the bill
       if len(self.cart)==0:
            print("cart is empty")
       else:
          for product in self.cart:
             print("product name",product["name"])
             print("product id=",product["id"])
             print("product price=",product["price"])
             print("---------------")
          total=0
          for product in self.cart:
             total+=product["price"]
            #for getting 10% discount
          if total>=5000:
                total=total-(total*10)/100
                print("Total bill=",total)
                
          else:
             print("Total bill=",total)
          print("thanks for shopping 😊",name)
          self.cart.clear() #empty the cart
cart=Shoppingcart()
print("🤩mega offer! get '10%' discount on 5000 ")
print("1.add product")
print("2.view cart")
print("3.remove product")
print("4.search product")
print("5.total no of product")
print("6.total")
print("7.checkout")
print("8.exit")
while True:
    choice=int(input("enter your choice"))
    if choice==1:
     cart.add_product()
    elif choice==2:
     cart.view_cart()
    elif choice==3:
     cart.remove_product()
    elif choice==4:
     cart.search_product()
    elif choice==5:
     cart.total_product()
    elif choice==6:
       cart.total()
    elif choice==7:
       cart.checkout()
    elif choice==8:
       print("thanks")
       break
    else:
       print("invalid choice")
       

       
        
       
       
       
    

          

    
        