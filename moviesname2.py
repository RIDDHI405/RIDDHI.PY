import random
iron_man = ["a genius billionaire inventor who uses advanced suits of armor for fight  ","action","sci-fi","marvel studios","terrorist group","robert downey jr.","armor"]
deadpool =["most crasy man in marvel who love kiling","action","healing powers","cancer","comedy","creepy scientist","experiment","revenge","marvel"]
guardians_of_the_galaxy =["a bunch of skilled criminals lead by peter quill","action","adventure","sci-fi","criminals","universe","space ship","revenge","marvel"]
thor =["god of thunder from asgard","action","fantasy","romance","hammer","odin","asgard","marvel"]
Doctor_strange = ["a doctor who become magician","action","fantasy","magic","marvel","doctor","great sorcerer","mysterious","doormamu"]
venom = ["a struggling journalist gain superpowers after becoming host of alien","marvel", "action", "sci-fi","Eddie","journalist","lethal abilities","experiment","symbiotic alien"]
X_Men = ["during experiment a men got healing powers and metal blades in arms","action","sci-fi","kidnap","marvel","wolverine","healing powers","blade in hands","X"]
spider_man = ["a high school student get bitten by a radioactive spider ","marvel" ," action"," sci-fi","peter"," spider","DNA","high school student"]
the_incredible_hulk = ["a scientist absorb too much gamma radiation ","marvel","action","sci-fi","green monster","transfornation","gamma radiation"]
Ghost_rider = ["a man on fire ridding bike known as devil","action","fantasy","fire ","spirits ","bike ","devil","special powers"]
Black_widow = ["a spy agent of shield","marvel","action","sci-fi","natasha romanoff","avenger","shield","spy","dark past"]
zootopia = ["a story of a rabbit","disney","animation","animals","police officer","sinister plot"]
mufasa = ["a story of a lion king","disney","animals","king","revenge","adventure","orphaned cub","animation"]
tangled = ["disney","family","love","long hair","lost princess","thief","young girl","animation"]
aladdin = ["thirf","three wishes","aladdin","princess","genie","disney"]
jungle_book = ["disney","animation","animals","jungle","advanture","mowgli"]
frozen = ["disney","queen","revenge","love","drama","fantasy","animation","elemential magic","ice"]
beauty_and_the_beast= [ "disney ","love","magic " ,"living objects","prince","monster","journey"]
cindrella = ["disney ","family","bad stepmom","magic","pumpkin","love","shoes"]


num = 0
movie = {"iron_man": iron_man,
         "guardians_of_the_galaxy ": guardians_of_the_galaxy ,
         "thor": thor ,
         "deadpool": deadpool,
         "Doctor_strange" :  Doctor_strange ,
         "venom" : venom,
         "X_Men" : X_Men,
         "spider_man" : spider_man,
         "the_incredible_hulk" : the_incredible_hulk,
         "Ghost_rider" : Ghost_rider ,
         "Black_widow" : Black_widow,
         "zootopia" : zootopia,
         "mufasa" :mufasa ,
         "tangled" :tangled, 
         "aladdin" :aladdin,
         "jungle_book" : jungle_book,
         "frozen" :frozen,
         "beauty_and_the_beast " : beauty_and_the_beast ,
         "cindrella": cindrella


         }

def answer():
    ans = input("Enter your answer: ")
    if ans == picked_movie:
        print("That's the right answer. The anime was",picked_movie)
    else:
        print("You lose and the anime was",picked_movie)


def hints():
    global num 
    if num < 3:
        if guess == "hint":
            print(genre[num])
        num += 1
    else:
        print("you are out of hints")
    

print("WELCOME TO GUESS THE MOVIE GAME")
print("\nRULE:- 1.You guess movie by there genre")

c = int(input("\npress 1 to continue or 0 to quite: "))
picked_movie = random.choice(list(movie.keys()))
count = 0
playing = True
while playing:
    if c == 0:
        playing = False

    else:
        genre = movie[picked_movie]
        guess1 = input("\nguess the movie characteristics: ")
        guess = guess1.strip().lower()

        if guess in genre:
            print("you are going to right direction.\nkeep guessing\n")

        elif guess == picked_movie:
            print("That's the right answer. The anime was",picked_movie)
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