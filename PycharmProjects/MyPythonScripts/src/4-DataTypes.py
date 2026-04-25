# DataTypes
# Types - String, Number, List, Tuple, Dictionary, Boolean

# Strings (Should be in Single or Double Quotes)
str1 = "Ravi"
str2 = "varma"
str3 = """ Malladi """
str4 = ''' Shikaruki '''

# Numbers
num1 = 223
flt1 = 6.0

# List - Collection of multiple datatypes, enclosed in [Square Brackets]. (collection of variables)
# Mutable i.e., we can edit a List

first_list = [str1, "DevOps", 45, num1, 6.11]
print(first_list) # Printing List

# Tuple - Collection of multiple datatypes, enclosed in (Round Brackets).
# Immutable i.e., we can not edit a Tuple, we can override.

first_tuple = (str1, "DevOps", 45, num1, 6.11)
print(first_tuple)  # Printing Tuple

# Dictionary - Collection of Key value pairs (key:value) & will be in {Curly Brackets}.
# The values can be of any data type String, Number, List, Tuple
first_dictionary = {"Name" : "ravi", "Weight" : 79, "Exercises" :["walking", "running", "jogging"] }
print(first_dictionary)

print("Variable first_list is a :", type(first_list))
print("Variable first_tuple is a :", type(first_tuple))
print("Variable first_dictionary is a :", type(first_dictionary))

# Boolean (Used when we are using Condition Checking)
# NO Double Quotes, NO Single Quotes, Starts with Capital T & F

x = True
y = False

print(x)
print(y)

print(type(x))
print(type(y))



