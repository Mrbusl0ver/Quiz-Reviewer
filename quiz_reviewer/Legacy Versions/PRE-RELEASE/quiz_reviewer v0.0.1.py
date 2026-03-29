print("______    ______     ______")
print("|     |   |     |   |      |")
print("|     |___|     |___|      |")
print("|                          |")
print("|__________________________|")
print("Hi!")
start = input("Do you want to play a game?(Y/N) ")
if start.lower() in ("y", "yes", "yez"):
    print("Ok! Let's start!")
else:
    print("Ok, bye.")
    quit()  # Prompts the user if they want to play the quiz

print("Math, Science, English, History")
subject = str(
    input(
        "I'll quiz you! Pick your subject from the choices above. Type STOP if you want to close the application. "
    )  # The user will pick a subject
)
if subject == "STOP":
    quit()
else:
    while subject:
        if subject.lower() == "math":  # This is the math test
            print("Great Choice!")
            print(" ")
            print("Algebra")
            mathtopic = input("What topic do you want to be rewiewed in?")
            while mathtopic:
                if mathtopic.lower() == "algebra":
                    print(" ")
                    mathscore = int(0)
                    print("a. 0 b. 2x c. x^2 d. 2")
                    Question1 = input("What is x+x? ")
                    if Question1.lower() == "b":
                        mathscore = mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                    print("a. Numerical Coefficient b. Algebraic Coefficient c. Constant d. Variable")
                    Question2 = input("What is 2 in 2x?")
                    if Question2.lower() == "a":
                        mathscore = mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    
                    print("Your score is:",mathscore)
                    
                else:
                    print(" ")
                print(
                    "There seems to be a spelling mistake or that topic isn't supported yet."
                )
                print(" ")
                print("Algebra")
                mathtopic = input("What topic do you want to be rewiewed in?")
                subject = str(input("I'll quiz you! Pick your subject from the choices above. Type STOP if you want to close the application. "))
    

            break
        elif subject.lower() == "Science":
            print("Great Choice!")
        elif subject.lower() == "english":
            print("Great choice!")
        elif subject.lower() == ("history", "social science"):
            print("Great choice!")
        else: #If the user inputs the text incorrectly, this shows up then user chooses a subject again
            print("                                          ")
            print(
                "There seems to be a spelling mistake or that subject isn't supported yet."
            )
            print("                                          ")
            subject = str(input("Please pick another subject: Math, Science, English or History" 
                )  
            )
