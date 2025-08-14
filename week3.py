#1.creating a function that calculates a percentage 
def calculate_discount(price,discount_percent):
    Price_after_discount=price-(discount_percent/100*price)
    if discount_percent >= 20:
        return f"The price after discount is {Price_after_discount}"
    else:
        return f"The price is {price} because the discount percentage is not 20 or greater "
    

#2.a function that prompts the user to enter the original price of an item and the discount percentage
def calculate_discount(price,discount_percent):
    Price_after_discount=price-(discount_percent/100*price)
    if discount_percent >= 20:
        return f"The price after discount is {Price_after_discount}"
    else:
        return f"The price is {price} because the discount percentage is not 20 or greater "
    #prompt the user for input
price=float(input("Enter price"))
discount_percent=float(input("enter the discount_percent:"))

#function call
print(calculate_discount(price,discount_percent))

