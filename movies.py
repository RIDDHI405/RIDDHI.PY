import random
naruto = ["action","adventure","shonen","ninja","fantasy","big 3"]
one_piece =["action","adventure","shonen","fantasy","big 3","pirate"]
bleach =["action","adventure","shonen","fantasy","big 3","soul reapers"]
code_geass =["action","fantasy","militry","smart","great ending"]

num = 0
# anime ki dictionary ko or bada karna hai
anime = {"naruto": naruto,
         "one piece": one_piece,
         "bleach":bleach ,
         "code geass": code_geass
         }

def answer():
    ans = input("Enter your answer: ")
    if ans == picked_anime:
        print("That's the right answer. The anime was",picked_anime)
    else:
        print("You lose and the anime was",picked_anime)


def hints():
    global num 
    if num < 3:
        if guess == "hint":
            print(genre[num])
        num += 1
    else:
        print("you are out of hints")
    

print("WELCOME TO GUESS THE ANIME GAME")
print("\nRULE:- 1.You guess anime by there genre")

c = int(input("\npress 1 to continue or 0 to quite: "))
picked_anime = random.choice(list(anime.keys()))
count = 0
playing = True
while playing:
    if c == 0:
        playing = False

    else:
        genre = anime[picked_anime]
        guess = input("\nguess the anime: ")

        if guess in genre:
            print("you are going to right direction.\nkeep guessing\n")

        elif guess == picked_anime:
            print("That's the right answer. The anime was",picked_anime)
            playing = False

        else:
            if guess == "hint":
                hints()
            else:
                print("try again\n")
        count += 1

        if count == 5:
            print("you are out of life line: ")
            answer()
            c = 0

print("Thanks for playing have a good day")