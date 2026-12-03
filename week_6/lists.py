import random

item1 = "apples" 
item2 = "bread"
item3 = "milk"
item4 = "eggs"

shopping_list = ["apples", "bread", "milk", "eggs"] 

#len()
""" print(f"We have {len(shopping_list)} items on the list.") """

#append()
""" shopping_list.append("cheese") """

#extend()
""" shopping_list.extend(["flour", "sugar", "beaking powder"]) """

#remove()
""" shopping_list.remove("eggs")

for item in shopping_list.copy():
    if item == "eggs":
        shopping_list.remove(item) """


 #count()
""" n = shopping_list.count("eggs")
print(f"There are {n} eggs on the list.") """


#index()
""" apple_index = shopping_list.index("apples")
shopping_list[apple_index] = "bananas"

print(f"You can find apples at {apple_index}") """


found = False

f""" or item in shopping_list:
    if item == "eggs":
        found = True
        break

if found:
    print("Eggs are already on the list.")
else:
    print("There are no eggs on the list.") """

""" print(f"We have {len(shopping_list)} items on the list.")

for item in shopping_list:
    print(item)
 """
 #sort
print(shopping_list)
shopping_list.sort(reverse=True)
print(shopping_list)

#reverse()
""" shopping_list=["apples", "bread", "milk", "eggs"]

print(shopping_list)

shopping_list.reverse()

print(shopping_list) """

""" for item in shopping_list:
    print(item) """

#random

shopping_list=["apples", "bread", "milk", "eggs"]

random_item=random.choice(shopping_list)
print(f"Random item: {random_item}")