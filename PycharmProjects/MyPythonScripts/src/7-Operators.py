#Operators:
# Arithmetic Operators(+ - * / %  ** //)
# Comparison Operators(>  <  ==  !=   >=  <=)
# Assignment Operators(= += -= *= /=  %= **=)
# Logical Operators(and &   or |   not)
# Membership Operators (in , not in) Ex: "ravi" in a list of strings, (Gives o/p as true/false)
# Identity Operator( is , is not) Ex: a is b (Gives o/p as true/false)

#-----------------------------------------------------------------
# Arithmetic Operators
x = 2
y = 5
# + is the Arithmetic Operator,   = is the Assignment Operator.
total = x + y
print (total)  # prints 7

total = x - y
print (total)  # prints -3

total = x * y
print (total) # prints 10

total = y / x
print (total) # prints 2.5

total = y % x # Modulus gives the Remainder
print (total) # prints 1

total = y ** x # Exponential 5 power 2 (5^2)
print (total)  # Prints 25

x = 26 ; y = 3 # Floor Division, prints Quotient
print(x//y)     # prints 8

#----------------------------------------------------------------
# Comparison Operators
a = 10
b = 20

out = (a > b)
print(out)

out = (a < b)
print(out)

out = (a == b)
print(out)

out = (a != b)
print(out)

out = (a >=b)
print(out)

out = (a <= b)
print(out)
#-------------------------------------------------------------------------
# Assignment Operators
c = 4 ; d = 2
c+=d      # c = c + d
print (c) # prints 6 ( Now c = 6)

c-=d      # c = c - d
print (c) # prints 4 ( Now c = 4)

c*=d      # c = c * d
print (c) # prints 8 (  Now c = 8 )

c/=d      # c = c/d
print (c) # prints 4.0 ( Now c = 4.0 )

c**=d     # c = c ^ d
print (c) # prints 16.0 ( Now c = 16.0 )

c%=d      # c = c%d
print (c) # prints 0.0 (Remainder)
#-------------------------------------------------------------------------
# Logical Operators
#and & (True - if all operands are True or else False)
#or | (False - if all operands False or else True)
#not (Negates the output, to change the output)

x = 10 ; y = 20 ; a = 1 ; b = 2

out = (x > y) and (a < b)
print (out)     # prints False

out = (x < y) & (a > b)
print (out)     # prints False

out = (x < y) and (a < b)
print (out)     # prints True
#------------------------------------
x = 10 ; y = 20 ; a = 1 ; b = 2

out = (x > y) or (a < b)
print (out)     # prints True

out = (x < y) | (a > b)
print (out)     # prints True

out = (x > y) or (a > b)
print (out)     # prints True ( If both are false then false )
#------------------------------------
x = 30 ; y = 20
out = (x > y)
print (out)
out = not(x > y) # not - changes the value from true to false
print (out)
#------------------------------------------------------------------
# Membership Operators
#used to check whether a value exists inside a sequence such as a string, list, tuple, set, or dictionary.
""""| Operator | Meaning                                          |
| -------- | ------------------------------------------------ |
| `in`     | Returns **True** if value exists in the sequence |
| `not in` | Returns **True** if value does **not** exist     |
 """
x = [10, 20, 30, 40]
print(20 in x)      # Returns True
print(50 not in x)  # Returns False Because 50 is not in the list.

y = ("str1", 74, 68, 93, "ravi")
print ("str1" in y)

# There should be no unassigned variables in the List or Tuple
# Membership with Dictionary
student = {"name": "John", "age": 20}
print("name" in student)  #Prints True
# ⚠️In dictionaries, the operator checks keys, not values.

str1 = "ravi varma malladi" # checks whether a substring is present in string.
print ("ravi" in str1) # prints true

#------------------------------------------------------------------------------------------
# Identity Operator
a =11 ; b=12
result = a is b
print (result)

result = a is not b
print (result)
#---------------------------------------------------------------------------------
