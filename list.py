# lesson 1: what is a Python list?
# a list is used to store multiple items in one variable.
# For example, instead of creating three separate varaibles:
toy1 = "lego"
toy2 = "car"
toy3 = "robot"
# we can use one list:
toys = ["LEGO", "CAR", "ROBOT"]
print(toys)

# challenge 1
# create a list called my_friends contaning five friends' names.
# print the list

my_friends = ["ALICE", "BOB", "CHARLIE", "DIANA", "ETHAN"]

# Print the list directly
print("My friends list:", my_friends)

# Optional: Print each friend on a separate line for better readability
print("\nFriends individually:")
for friend in my_friends:
    print(friend)

# Lesson 2: access item in a list
# Python uses index numbers to access list items.
# Important: python starts counting from zero.
fruits = ["APPLE", "BANANA", "ORANGE", "MANGO"]
print(fruits[0])
print(fruits[1])
print(fruits[2])

# challenge 2
# create a list of five favorite foods.
# print the first food.
# print the third food.
# print the last food.

# Create a list of five favorite foods
favorite_foods = ["pizza", "Fried Chicken", "ice cream", "pasta", "tacos"]

# Print the first food
print(favorite_foods[0])

# Print the third food
print(favorite_foods[2])

# Print the last food
print(favorite_foods[-1])

# Lesson 3: Add items to a list
# use append() to add a new item.
fuits = ["Apple", "Banana"]
fruits.append("Orange")
print(fruits)

# challenge 3
# Create a list called shopping_list.
# add these items:
# milk
# Bread
# Eggs
# Apples
# print the final shoppiing

shopping_list = ["Milk", "Bread", "Eggs", "Apples"]
print(shopping_list)



# challenge 4
# Create a list of five toys.
# Remove one toy using remove().
# Remove another toy using pop().
# print the remaining toys.

# Create a list of five toys
toys = ["Teddy Bear", "Lego", "Rubik's Cube", "Action Figure", "Doll"]

# Remove one toy using remove() (by value)
toys.remove("Lego")

# Remove another toy using pop() (by index)
toys.pop(2)  # Removes "Action Figure"

# Print the remaining toys
print(toys)

# lesson 5: count and check list items
# Use len() to count the number of items
# Use in to check wether an item exits.
fruits = ["APPLE", "BANANA", "ORANGE"]
print(len(fruits))
if"Apple" in fruits:
    print("Apple is in the list!")
else:
    print("Apple is not in the list!")

# Challenge 5
# create a list of five favrite games.
# count the games.
# Ask the user to enter a game name.
# check whether the game exists in the list.
# Display an appropriate message


# Create a list of five favorite games
games = ["Minecraft", "Roblox", "Fortnite", "Grand theft auto 6", "Rocket League"]

# Count the games
print("Number of games:", len(games))

# Ask the user to enter a game name
game_name = input("Enter a game name: ")

# Check whether the game exists in the list
if game_name in games:
    print(game_name, "exists in the list.")
else:
    print(game_name, "does not exist in the list.")

# lesson 6: Loop through a list
# A for loop allows us to display every item i n a list.
fruit = ["Apple", "Banana", "Orange"]
for fruit in fruit:
    print(fruit)


# Challenge 6
# Create a list of five school subjects.
# Use a for loop to print each subject with its number.

# Create a list of five school subjects
subjects = ["Math", "English", "Science", "History", "Art"]

# Use a for loop to print each subject with its number
for i in range(len(subjects)):
    print(i + 1, "-", subjects[i])