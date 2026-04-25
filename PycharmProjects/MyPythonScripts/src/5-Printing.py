name = "SS Rajamouli"
movie = "Varanasi"
Actor = "Mahesh Babu"
Year = 2026

print ("The name of the Director is :", name)

# U can add the variable at the start or at the end of the string.
print ("The title of the movie is {}".format(movie))
print ("{} is the title of the movie".format(movie))

# U can have Multiple Variables in the string by using format and Multiple Arguments
print ("the title of the movie is {} and is directed by {}".format(movie, name))

# With f function u can have variables inside the string in curly brackets. There should be no space after f
print (f"the title of the movie is {movie}, directed by {name} & the main lead is {Actor}")

# Concatination - used to add multiple strings.
print ("The name of the movie is " + movie + " and is directed by " + name )



