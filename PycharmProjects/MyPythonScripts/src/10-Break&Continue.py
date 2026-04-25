# break
for i in "DevOps":
    print(i)
    if i == "O":
        print("Found my data")
        break
print("Out of the loop")

# continue
for i in "DevOps":
    if i == "O":
      print("Found my data")
      continue
    print (f"the value of i is {i}")
print("Out of the loop")
#-------------------------------------------------------------------------------------
import random
Batsmen = ["rohit", "kohli", "sachin", "dhoni", "sehwag"]

random.shuffle(Batsmen)
print(Batsmen)

best_batsman = random.choice(Batsmen)
print(best_batsman)
#------------------------------------------------------------------------------------------

VACCINES = ["Covaxin", "Pfizer", "Sputnik V", "Moderna", "Astra Zeneca", "CoronaVac"]
random.shuffle(VACCINES)
print(VACCINES)

LUCKY = random.choice(VACCINES)
print(LUCKY)

for vac in VACCINES:
    print(f"******TESTING VACCINE {vac}")
    if vac == LUCKY:
        print("####################################")
        print(f"{LUCKY} Vaccine, Test SUCCESSFUL")
        print("####################################")
        print()
        break # when the Vaccine is successful it will not check other vaccines it will break
        # continue- if we give continue here instead of break it will check all vaccines even when the test successful
    print("####################################")
    print("Test Failed")
    print("####################################")
    print()
