"""Optimized coffee machine: data-driven menu, single payment/resource check
functions instead of repeated branches, integer cents to avoid float errors."""
MENU = {
    "espresso": {"ingredients": {"water": 50, "coffee": 18}, "cost": 150},
    "latte": {"ingredients": {"water": 200, "milk": 150, "coffee": 24}, "cost": 250},
    "cappuccino": {"ingredients": {"water": 250, "milk": 100, "coffee": 24}, "cost": 300},
}
COINS = {"quarters": 25, "dimes": 10, "nickels": 5, "pennies": 1}
resources = {"water": 300, "milk": 200, "coffee": 100}
money = 500  # cents


def report():
    for k, v in resources.items():
        print(f"{k.title()}: {v}{'ml' if k != 'coffee' else 'g'}")
    print(f"Money: ${money / 100:.2f}")


while True:
    choice = input("What would you like? (espresso/latte/cappuccino): ").lower()
    if choice == "off":
        break
    if choice == "report":
        report()
        continue
    drink = MENU.get(choice)
    if not drink:
        continue
    lacking = [i for i, amt in drink["ingredients"].items() if resources[i] < amt]
    if lacking:
        print(f"Sorry, not enough {lacking[0]}.")
        continue
    paid = sum(int(input(f"How many {c}? ")) * v for c, v in COINS.items())
    if paid < drink["cost"]:
        print("Sorry, that's not enough money. Money refunded.")
        continue
    if paid > drink["cost"]:
        print(f"Here is ${(paid - drink['cost']) / 100:.2f} in change.")
    for i, amt in drink["ingredients"].items():
        resources[i] -= amt
    money += drink["cost"]
    print(f"Here is your {choice}. Enjoy!")
