DRINKS={'HOT COFFEE':50,
        'SPECIAL COFFEE':60,
        'COLD COFFEE':50,
        'ESPRESSO COFFEE':60,
        }
#GREET
print("WELCOME TO PYTHON COFFEE")
print("'HOT COFFEE':Rs50\n'SPECIAL COFFEE':Rs60\n'COLD COFFEE':Rs50\n'ESPRESSO COFFEE':Rs60")
order_total= 0 #item_1 + item_2 = order_total

item_1=input("Enter the name of item you want to order:")

if item_1 in DRINKS:
    order_total += DRINKS[item_1] 
    print(f"your item{item_1}has been added to your order")
else:
    print(f"ordered item{item_1} is not available yet")
    
another_order = input("Do you want to add another item(YES/NO):")
if another_order =='YES':
    item_2=input("Enter the name of second item:")
    if item_2 in DRINKS:
     order_total += DRINKS[item_2]
     print(f"Item'{item_2}'has been added to order")
    else:
     print(f"ordered item'{item_2}' is not available yet!")

    
    print(f"The total amount of item to pay is:'Rs{order_total}'")
