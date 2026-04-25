#if elif else condition:
x = 20
if x > 20:
    print("x is greater than 20")
else:
    print("x is less than 20")
#-----------------------------------------------------------------------
y = int(input ("Enter the value:"))
if y > 100:
    print("y is greater than 100")
elif y < 100:
    print("y is less than 100")
else:
    print("y is equal to 100")
#-------------------------------------------------------------------------
DevOps = ["AWS","AZURE","GCP","Docker", "Kubernetes" ]
Development =("Java", "Python", "C#", "Ruby")
cntr_emply1 = {"Name" : "John", "Skill" : "AI", "2nd Skill": "GenAI"}
cntr_emply2 = {"Name" : "Rock", "Skill" : "MLops", "2nd Skill": "ML"}

usr_skill = input("Enter the Required Skill: ")

if usr_skill in DevOps:
    print(f"We have people with {usr_skill} skills in DevOps Team")
elif usr_skill in Development:
    print(f"We have people with {usr_skill} skills in Development Team")
elif (usr_skill in cntr_emply1.values()) or (usr_skill in cntr_emply2.values()):
    print(f"We have people with {usr_skill} skills in Contract Employees")
else:
    print(f"Please check the skill mentioned \"{usr_skill}\", it might be Wrong, it doesn't exist")
print('Thank You "You are Welcome" .')
#-------------------------------------------------------------------------
