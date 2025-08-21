import random
import game_data as gd
import art

final_score = 0      

correct = True

identifier_A = random.randint(0,len(gd.data)-1)  #Fixes the Random value for A




def checker(question):

    global identifier_A
    global identifier_B
    global final_score

    if question == "a":
        if gd.data[identifier_A]["follower_count"] > gd.data[identifier_B]["follower_count"]:
            final_score+=1
            identifier_A = identifier_B
            return True
        else:
            print(f"Sorry, thats wrong, final score:{final_score}")
            return False

    elif question == "b":
        if gd.data[identifier_B]["follower_count"] > gd.data[identifier_A]["follower_count"]:
            final_score+=1
            identifier_A = identifier_A
            return True
        else:
            print(f"Sorry, thats wrong, final score:{final_score}")
            return False

while correct:


      #Fixes the Random value for A
    identifier_B = random.randint(0,len(gd.data)-1)

    # Compare A : Name, 'a' occupation , 'from' place
    print(art.logo)   # Prints logo of the art

    if final_score>0:
        print(f"You are right! Current Score:{final_score}")

    print(f"Compare A: {gd.data[identifier_A]["name"]}, a {gd.data[identifier_A]["description"]},from {gd.data[identifier_A]["country"]} ")

    #Compare B:
    print(art.vs)  # Prints vs between A and B

    print(f"Compare B: {gd.data[identifier_B]["name"]}, a {gd.data[identifier_B]["description"]},from {gd.data[identifier_B]["country"]} ")

    correct = checker(input("Who has more followers? Type 'A' or 'B':" ).lower())

    if correct == True:
        print(" "*200)







