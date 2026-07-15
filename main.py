from data import MENU, resources 
profit= 0
def give_report():
    """gives report of the resources and profit """
    print(f"water= {resources['water']}ml ")
    print(f"milk= {resources['milk']}ml ")
    print(f"coffee= {resources['coffee']}g ")
    print(f"profit= ${profit} ")
def check_ingredients(drink_ingredients, ing_to_add):
    for item in drink_ingredients:
        if drink_ingredients[item]>ing_to_add[item]:
            print(f"Sorry there's not enough {item} ")
            return False
        if drink_ingredients[item]<= ing_to_add[item]:
            return True
def charge(payment):
    print(f"The cost of {choice} is $ {MENU[choice]['cost']} only ")
    money= int(input("How many quarter: "))*0.25
    money+= int(input("How many dimes: "))*0.10
    money+= int(input("How many nickles: "))*0.05
    money+= int(input("How many pennies: "))*0.01
    if money<payment:
        global profit
        print("insufficient amount.. The money is refunded. ")
        return False
    elif money > payment:
        change= round(money-payment,2)
        profit+=payment
        print(f"Here's your ${change} change")
        return True
    else:
        profit+=payment
        return True
def make_coffee(ing_to_cut,ing_to_cut_from):
    for item in ing_to_cut:
        resources[item]-=ing_to_cut[item]

is_on= True
while is_on:
    choice= input("What would you like, type espresso, latte or cappuccino: ").lower()
    if 'off' in choice:
        is_on= False
    elif 'report' in choice:
        give_report()
    elif 'espresso' or 'latte' or 'cappuccino' in choice:
        drink_ing= MENU[choice]['ingredients']
        is_available= check_ingredients(drink_ing, resources)
        if is_available== True:
            drink_cost= MENU[choice]['cost']
            paid= charge(drink_cost)
            if paid== True:
                make_coffee(drink_ing, resources)
                print(f"Enjoy your {choice} ☕ ")
            
            
        