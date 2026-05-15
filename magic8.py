import random
import time

play = True

while play:

    # Get question from user
    question = input("What is your question? ")

    # Show user you're thinking
    print("Thinking...")
    time.sleep(3.5)

    answerbank = ["Mibbies aye",	"Deffo, big man", "Ma heid's burstin', try again", "Mibbies naw",
    "100 percent, mucker", "Probably aye", "No the noo, ask me later when I've calmed doon", "Naw",
    "Oh aye", "Looking likely so it is", "Naaawwwwwww",	"Whit are you talkin' aboot?",
    "Totally",	"Aye",	"Literally nae chance",	"Pshhhhhh, aye that'll be right",
    "Guaran-f'ing-teed", "Without a doubt it's gonny happen", "Ask a bit nicer, ya clown", "Not a chance"]

    #Randomly selecting an answer
    answer = random.sample(answerbank, 1)

    # Printing the random answer NICELY
    print(str(answer).replace("[","").replace("]",""))

    # Asking user if they want to play again
    again=str(input("Do you want to play again, type 'yes' or 'no' "))
    if again == "no":
        play = False
