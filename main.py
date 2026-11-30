#places where the delivery is available
def regions():
 places = {
 "town region" : 1,
 "runyenjes" : 2,
 "muthatari" : 3,
 "none of the above" : 4
 }
 return places
#existing goods available in store
def previously_available():
   availables = {
      "apple" : {
         "price" : 3500,"quantity" : 2
      },
      "banana" : {
         "price" : 1500,"quantity" : 3
      },
      "tomatoes" : {
         "price" :20 , "quantity":6
      },
      "potatoes" : {
         "price":450,"quantity":1
      }
   }
   
   return availables
inventory = previously_available()
   
def display_goods(inventory):
    print("\n AVAILABLE PRODUCTS")
    for good,details in inventory.items():
       print(f"{good},ksh : details['price'],stock: details['quantity']")

#adding new products to the store
def adding_products(inventory):
    number = int(input("Enter the number of goods you want to add" \
    " to inventory : "))
    for i in range(number):
      good = input("Enter the good you want to add to the inventory : ")
      quantity = int(input("enter the quantity of the new goods : "))
      price = float(input("Enter the price of the good : "))

      if good in inventory:
         good["quantity"] += quantity
         good["price"] += price
      else:
        inventory[good] = {"price":price,"quantity": quantity}
    
    return inventory

def register_customers():
   customer = {}
   name = input("Enter your name : ")
   id_number = input("Enter your id number : ")
   customer["name"] = name
   customer["id_number"] = id_number
   
   return customer


#allowing customers to place orders
def make_orders(customer):
   name = input("enter your name : ")
   wants = []
   if name.lower() == customer['name'].lower():
      number = int(input("enter the number of goods you want to purchase :"))
      for i in range(number):
        good = input("enter the good you want to purchase : ")
        amount = int(input(f"Enter the amount of {good} you want to p :"))
        if amount > 0:
          wants.append([good.lower(),amount])
        else:
           print("please input an amount greater than zero")  
        
   else:
      print("you need to be registered to make purchases")
   return wants   

#validating payments of the orders made in the function make orders
def validate_payment(inventory,order):
   total_cost = 0

   for good,quantity in order:
      if good in inventory:
        if quantity <= inventory[good]["quantity"]:
          print("the quantity you want to purchase is available")
          price = inventory[good]["price"]
          cost = price * quantity
          inventory[good]["quantity"] -= quantity
          total_cost += cost
          print(f"{good} : ksh{cost}")
        else:
           print("try purchasing a smaller amount please")  
      else:
         print("the commodity you want to purchase is not in stock")   
   return total_cost

   
#calculating the order total , discount and delivery costs
def order(total):
   destination = input("enter your place of stay : ")
   if destination == "1":
      delivery_cost = 600
   elif destination == "2":
      delivery_cost = 700
   elif destination == "3":
      delivery_cost = 800
   elif destination == "4":
      delivery_cost = 1000         
   order_total = total
   if order_total < 5000:
      discount = 0
      
   elif order_total < 10000:
      discount = 0.05 * order_total

   elif order_total < 19999:
      discount = 0.10 * order_total

   elif order_total >= 20000:
      discount = 0.15 * order_total

   total_cost = (order_total + delivery_cost)  - discount
   return total_cost



#displaying order receipts
def display_receipt(customer,inventory):
   print(f"Name of the customer : {customer['name']}")
   print("the  available products in store :",inventory)
   print("the goods bought : ",order)
   
print("the available regions for delivery : ",regions())   
register_customers()


               
         
   
