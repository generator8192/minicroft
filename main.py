import random
import sys

print("minicroft 0.0.1 alpha")

run = True
choice = ""
acts = ["farm food", "farm resources", "build house", "eat", "pay taxes"]
resources = ["stone", "wood", "metal"]

hunger = 0
hp = 100
metal = 0
stone = 0
wood = 0
food = 0
torenthouses = 0
taxes = ""
stats = ""

while run:
    if hp <= 0:
        print("you are dead")
        sys.exit()
    if hp > 100:
        hp = 100
    if hunger > 19:
        hp = round(hp - 0.1, 1)
    if hunger < 2 and hp < 100:
        hp = round(hp + 0.1, 1)

    if taxes == "" and metal > 0 and stone > 0 and wood > 0:
        taxsum = (wood + stone + metal + torenthouses) // 3
        if taxsum > 0:
            taxes = random.choice(resources) + ": " + str(taxsum)

    stats = "hp: " + str(hp) + ", hunger: " + str(hunger) + ", houses: " + str(torenthouses) + ", metal: " + str(metal) + ", stone: " + str(stone) + ", wood: " + str(wood) + ", food: " + str(food) + ", taxes: " + str(taxes)
    for _ in range(torenthouses):
        rentfarm = random.choice(resources)
        if rentfarm == "stone":
            stone += random.randint(0, 600)
        if rentfarm == "metal":
            metal += random.randint(0, 600)
        if rentfarm == "wood":
            wood += random.randint(0, 600)
    if choice == "":
        try:
            print("actions: ", acts)
            print("stats: ", stats)
            choice = acts[int(input("select your choice (0-4): "))]
        except (ValueError, IndexError):
            print("select from 0-4!")
        finally:
            if choice != "":
                print("you selected", choice)

    if choice == "farm food":
        hunger += 2
        food += random.randint(0, 30)
        choice = ""

    if choice == "eat":
        if food > 0 and hunger > 0:
            toeat = min(food, hunger)
            food -= toeat
            hunger -= toeat
        elif food <= 0:
            print("you have no food!")
        else:
            print("you are not hungry!")
        choice = ""

    if choice == "farm resources":
        hunger += 2
        tofarm = random.choice(resources)
        if tofarm == "stone":
            stone += random.randint(0, 600)
        if tofarm == "metal":
            metal += random.randint(0, 600)
        if tofarm == "wood":
            wood += random.randint(0, 600)
        choice = ""

    if choice == "build house":
        if wood >= 100 and stone >= 50:
            wood -= 100
            stone -= 50
            torenthouses += 1
            hunger += 4
        else:
            print("not enough resources! need 100 wood and 50 stone")
        choice = ""

    if choice == "pay taxes":
        if taxes == "":
            print("you have no taxes!")
        else:
            resname, amountstr = taxes.split(":")
            resname = resname.strip()
            taxamount = int(amountstr.strip())

            if resname == "stone":
                stone -= taxamount
                if stone < 0:
                    taxes = "stone: " + str(-stone)
                    stone = 0
                else:
                    taxes = ""

            elif resname == "metal":
                metal -= taxamount
                if metal < 0:
                    taxes = "metal: " + str(-metal)
                    metal = 0
                else:
                    taxes = ""

            elif resname == "wood":
                wood -= taxamount
                if wood < 0:
                    taxes = "wood: " + str(-wood)
                    wood = 0
                else:
                    taxes = ""

            if taxes == "":
                print("taxes paid!")
            else:
                print("you need to pay: " + taxes)
        choice = ""

