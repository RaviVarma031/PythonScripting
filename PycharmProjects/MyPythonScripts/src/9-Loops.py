# Loops - Used for repetitive task
#Loops in Python are used to repeat a block of code multiple times.
# Python mainly has two types of loops:

# For - Used when you know how many times to repeat or want to iterate over a sequence (like a list, string, range, etc.).
# For loop iterates over a sequence
# While - Repeats as long as a condition is True.
# While loop iterates over a condition

# For
for i in range(5):
    print(i) # prints 0 1 2 3 4 Vertically in a line

PLANET = "EARTH"
for i in PLANET:
    print("value of i is:" , i)

for i in PLANET:
    print(i, end="") # to print all the characters in single line.
print()

"""fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit) # prints apple then banana then cherry """
# Nested Loop (Loop inside a Loop)
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(" ")
    for i in fruit:
        print (i)

# While
x = 0
while x <= 5:
    print ("Looping:")
    print("The value of x is:" , x)
    x+=1   # prints 0 1 2 3 4 Vertically in a line
print ("Rest of the code")

# This runs an infinite Loop because the condition will be always true here
import time # Always write import statements at the top
y = 2
while True:
    print ("The value of y is:" , y)
    y*=2
    time.sleep(1)