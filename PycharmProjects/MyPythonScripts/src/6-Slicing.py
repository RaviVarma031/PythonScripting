course = "Python For DevOps"
print (course) # Prints Python For DevOps

print (course[0]) # Gives Output as P, here index 0 means First literal in the String
print (course[1]) # Prints y
print (course[2]) # Prints t

# Python also having negative Indexing 
# For suppose here if we give index as -1 it prints the last character in the String
print (course[-1]) # Prints s
print (course[-2]) # Prints p
print (course[-3]) # Prints O

# Slicing a String -> means getting a SubString from String
print (course[1:6]) # It prints ython from index 1 (course = "Python For DevOps")
print (course[:]) # if we don't give any index values it will print the entire String from start to finish.
print (course[:6]) # Prints Python [:6] means [0:6]
print (course[7:]) # Prints (For DevOps) [7:] means from 7 to lat literal
print (course[7:-1]) # Prints (For DevOp) from 7 to last but one literal

print (course[::2]) # Prints Every second literal in String

# Slicing List
devops = ["aws", "azure", "gcp", "docker", "kubernetes", "jenkins"]
print (devops[0])   # prints aws
print (devops[1])   # prints azure

print (devops[-1])  # prints jenkins
print (devops[-2])  # prints kubernetes

# Slicing List further # devops = ["aws", "azure", "gcp", "docker", "kubernetes", "jenkins"]

print (devops[2:5])  # prints List [ 'gcp', 'docker', 'kubernetes' ]

print (devops [2:5] [1]) # prints docker bcz after slicing docker becomes as index 1 in List

print (devops[2:5] [1] [3:6]) # prints ker after slicing further

print (devops[2:5] [1] [3:6] [1]) # prints e in ker, now we cant slice in further

# Slicing tuple further # devops = ("aws", "azure", "gcp", "docker", "kubernetes", "jenkins")

devops = ("aws", "azure", "gcp", "docker", "kubernetes", "jenkins")

print (devops[2:5])  # prints Tuple ( 'gcp', 'docker', 'kubernetes' )

print (devops [2:5] [1]) # prints docker bcz after slicing docker becomes as index 1 in List

print (devops[2:5] [1] [3:6]) # prints ker after slicing further

print (devops[2:5] [1] [3:6] [1]) # prints e in ker, now we cant slice in further


# Dictionary Example

Skills = {"DevOps" : ("AWS", "Azure", "GCP", "Docker", "Kubernetes", "Jenkins"),
          "Development" : ["Java", "Python", "NodeJS"]}

print (Skills) # Prints {'DevOps': ('AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'Jenkins'), 'Development': ['Java', 'Python', 'NodeJS']}
print (Skills["DevOps"]) # Prints  ('AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'Jenkins')
print (Skills["Development"]) # Prints ['Java', 'Python', 'NodeJS']

print (Skills["DevOps"][1]) # Prints Azure
print (Skills["Development"][2]) # Prints NodeJS

print (Skills["DevOps"][4][0:4]) # Prints kube
print (Skills["Development"][1][2:]) # Prints thon