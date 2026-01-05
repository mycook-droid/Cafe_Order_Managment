from difflib import get_close_matches
print("Welcome To our Restaurant ")
menu_card = {"pizza": 110,
             "burger": 70,
             "puffs": 49,
             "tacos": 55,
             "dessert": 89,
             "drink": 30}
for k, v in menu_card.items():
    print(k, ":", v)

bill = 0
ordered = []

order = input("Order your 1st item - ").lower()
hint = ""
if order in menu_card:
    bill += menu_card[order]
    ordered.append(order)
else:
    suggestions = get_close_matches(order, menu_card.keys(), n=1, cutoff=0.6)
    if suggestions:
        suggestion = suggestions[0]
        confirm = input(f"Did you mean {suggestion} ? (yes/no): ").lower()
        if confirm == "yes":
            bill += menu_card[suggestion]
            ordered.append(suggestion)
        else:
            print("Pardon ser! we dont serve that")
    else:
        print("Pardon ser! we dont serve that")
while True:
    add_on = input("Do you Want Anything else - ").lower()
    if add_on == "no":
        break
    elif add_on in menu_card:
        bill += menu_card[add_on]
        ordered.append(add_on)
    else:
        suggestions = get_close_matches(add_on, menu_card.keys(), n=1, cutoff=0.6)
        if suggestions:
            suggestion = suggestions[0]
            confirm = input(f"Did you mean {suggestion} ? (yes/no): ").lower()
            if confirm == "yes":
                bill += menu_card[suggestion]
                ordered.append(suggestion)
            else:
                print("Pardon ser! we dont serve that")
        else:
            print("Pardon ser! we dont serve that")

print("-----------Order Summary----------")
print(f"Your ordered: {','.join(ordered)}")
print(f"You have to Pay ${bill}")
print("---------Thanks For Ordering-----------")
