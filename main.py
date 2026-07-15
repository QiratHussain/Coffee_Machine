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
            return False
        if drink_ingredients[item]<= ing_to_add[item]:
            return True
        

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
        print(is_available)