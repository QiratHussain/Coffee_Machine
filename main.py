from data import MENU, resources 
profit= 0
def give_report():
    """gives report of the resources and profit """
    print(f"water= {resources['water']}ml ")
    print(f"milk= {resources['milk']}ml ")
    print(f"coffee= {resources['coffee']}g ")
    print(f"profit= ${profit} ")


is_on= True
while is_on:
    choice= input("What would you like, type espresso, latte or cappuccino: ").lower()
    if 'off' in choice:
        is_on= False
    elif 'report' in choice:
        give_report()
