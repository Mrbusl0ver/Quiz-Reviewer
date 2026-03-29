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
            mathtopic = input("What topic do you want to be rewiewed in? ")
            while mathtopic:
                if mathtopic.lower() == "algebra":
                    print(" ")
                    print("This exam is worth 25 items")
                    print(" ")
                    mathscore = int(0)
                    print("a. 0 b. 2x c. x^2 d. 2")
                    MathQuestion1 = input("What is x+x? ")
                    if MathQuestion1.lower() == "b":
                        mathscore = mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                    print("a. Numerical Coefficient b. Algebraic Coefficient c. Constant d. Variable")
                    MathQuestion2 = input("What is 2 in 2x? ")
                    if MathQuestion2.lower() == "a":
                        mathscore = mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
        
                    print(" ")
                    print("a. Numerical Coefficient b. Algebraic Constant c. Variable d. Constant")
                    MathQuestion3 = input("What is 9 in 8x + 9 ")
                    if MathQuestion3 == "d":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                        
                    print("a. Numerical Coefficient b. Algebraic Constant c. Variable d. Constant")
                    MathQuestion4 = input("What is x in 2 + x + 3y?")
                    if MathQuestion4.lower() == "c":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                    #this is line 67 so this should not have code
                    print("a. 2x b. 0 c. 4x d. 5x")
                    MathQuestion5 = input("Simpify: 2x - 3x + x")
                    if MathQuestion5.lower() == "b":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                        
                    print("a. 8 b. 5 c. 8/5 d. 5/8")
                    MathQuestion6 = input("What is the solution set in: x/8 + x/2 = 1?")
                    if MathQuestion6.lower() == "c":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                    
                    print("Your score is:",mathscore)
                    
                    
                else:
                    print(" ")
                print(
                    "There seems to be a spelling mistake or that topic isn't supported yet."
                )
                print(" ")
                print("Math, Science, English, History")
                subject = str(input("Well done! If you want to quiz yourself more, pick from the subjects above. Type STOP if you want to close the application. "))
    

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
