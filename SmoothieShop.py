def Smoothie_Details(SmoothieType, Quantity, Paid):
          if Quantity==1:
                  order_detail = f"Order Details: one {SmoothieType} smoothie."
          else:
                  order_detail = f"Order Details: {Quantity} {SmoothieType} smoothies."
          
          print(order_detail)

          if Paid == False:
                  print("Please pay soon receive your order.")

def main():
        SmoothieType = input("What smoothie would you like to order? ")
        Quantity = int(input("How many smoothie (1-5)? "))
        if(Quantity>5 or Quantity<1):
            print("Write a valid value between 1-5 \n")
            main()
        Paid = bool(input("Have you paid for your order (True or False)? "))
        Random = int(input("Random= "))
        i=0
        while i<Random:
          Smoothie_Details(SmoothieType, Quantity, Paid)
          i=i+1
main()