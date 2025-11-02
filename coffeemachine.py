# --- DATA ---
MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100
}


resources["money"] = 0

# --- HELPER FUNCTIONS ---

def check_resources(drink_ingredients):
    """
    Checks if there are enough resources to make the drink.
    Returns True if resources are sufficient, False otherwise.
    """
    for item in drink_ingredients:
        if drink_ingredients[item] > resources[item]:
            print(f"Sorry, there is not enough {item}.")
            return False
    return True


def process_payment():
    
    print("Please insert coins.")
    total = int(input("How many quarters?: ")) * 0.25
    total += int(input("How many dimes?: ")) * 0.10
    total += int(input("How many nickels?: ")) * 0.05
    total += int(input("How many pennis?: ")) * 0.01
    return total


def make_coffee(drink_name, drink_ingredients):
    
    for item in drink_ingredients:
        resources[item] -= drink_ingredients[item]
    print(f"Here is your {drink_name}! Have a good day! ☕")


# --- MAIN PROGRAM LOOP ---

is_true = True
while is_true:
    user_choice = input("What would you like? (espresso/latte/cappuccino): ").lower()

    if user_choice == "off":
        # Shuts down the machine
        is_true = False
    elif user_choice == 'report':
        # Prints a report of all resources
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money: ${resources['money']:.2f}")
    elif user_choice in MENU:
        drink = MENU[user_choice]
        
        # 1. Check resources FIRST
        if check_resources(drink["ingredients"]):
            
            # 2. Process payment
            payment = process_payment()
            drink_cost = drink["cost"]
            
            # 3. Check if transaction is successful
            if payment >= drink_cost:
                # Add payment to profit
                resources["money"] += drink_cost
                
                # Give change
                change = payment - drink_cost
                print(f"Here is your change of ${change:.2f}")
                
                # 4. Make the coffee
                make_coffee(user_choice, drink["ingredients"])
            else:
                print("Sorry, that's not enough money. Money refunded.")
            
    else:
        print("Invalid selection. Please choose from the menu.")