print("______    ______     ______      ________________        ______    ______     ______")
print("|     |   |     |   |      |     |  ____________ |       |     |   |     |   |      |")
print("|     |___|     |___|      |     | |           | |       |     |___|     |___|      |")
print("|                          |     | |___________| |       |                          |")
print("|__________________________|     |_______________|       |__________________________|")
print("Hi!")
start = input("Start the application?(Y/N) ")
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
                    print("This exam also covers the topics of algebra such as simplifying expressions, solving expressions and laws of exponents")
                    print(" ")
                    mathscore = int(0)
                    print("a. a letter with a fixed value b. a letter the represents a number c. a solution d. a mathematical symbol") #Question 1
                    MathQuestion1 = input("1. What is a Variable? ")
                    if MathQuestion1.lower() == "b":
                        mathscore = mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong! The answer was b.")
                    print(" ")
                    print("a. Numerical Coefficient b. Algebraic Coefficient c. Constant d. Variable") # Question 2
                    MathQuestion2 = input("2. What is 2 in 2x? ")
                    if MathQuestion2.lower() == "a":
                        mathscore = mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
        
                    print(" ")
                    print("a. Numerical Coefficient b. Algebraic Constant c. Variable d. Constant")
                    MathQuestion3 = input("3. What is 9 in 8x + 9 ")
                    if MathQuestion3 == "d":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                        
                    print("a. Numerical Coefficient b. Algebraic Constant c. Variable d. Constant")
                    MathQuestion4 = input("4. What is x in 2 + x + 3y?")
                    if MathQuestion4.lower() == "c":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                    #this is line 67 so this should not have code
                    print("a. 2x b. 0 c. 4x d. 5x")
                    MathQuestion5 = input("5. Simpify: 2x - 3x + x")
                    if MathQuestion5.lower() == "b":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                        
                    print("a. 4 b. 5 c. 6 d. 7")
                    MathQuestion6 = input("6. What is the solution set of: x+9=15")
                    if MathQuestion6.lower() == "c":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                    
                    print("a. 16 b. 17 c. 18 d. 19")
                    MathQuestion7 = input("Evaluate 4x+2 if x = 4")
                    if MathQuestion7.lower() == "c":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                        
                    print("a. 1 b. 2 c. 3 d. 4")
                    MathQuestion8 = input("What is the solution set of: 5y = 20?")
                    if MathQuestion8.lower() == "d":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                        
                    print("a. 3 b. 6 c. 9 d. 12" )
                    MathQuestion8 = input("Find the solution set for: 3x + 2 = 11")
                    if MathQuestion8.lower() == "a":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                        
                    print("a. 2. b. 5 c. 7 d. 10 ")
                    MathQuestion9 = input("Find the solution set for: 2x - 3 = 7")
                    if MathQuestion9.lower() == "b":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                        
                    print("a. 3x + 4 b. 3x + 12 c. x+4 d. x+12 ")
                    MathQuestion10 = input("Simplify 3(x+4)")
                    if MathQuestion10.lower() == "b":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                    
                    print("a. x^2 + 25 b. x^2 - 25 c. x^2 + 10 d. x^2 - 10")
                    MathQuestion11 = input("Expand: (x+5)(x-5)")
                    if MathQuestion11.lower() == "b":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                    
                    print("a. x² + 6x - 5 b. x² - 6x + 5 c. x² - 6x - 5 d. x² + 6x + 5")
                    MathQuestion12 = input("Expand: (x+5)(x+1)")
                    if MathQuestion12.lower() == "d":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                        
                    print("a. 23 b. 26 c. 29 d. 32")
                    MathQuestion13 = input("Evaluate: 3x+23-2y = 25 when x = 2 y = 3")
                    if MathQuestion13.lower() == "a":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                    
                    print("a. 1 b. -1 c. 2 d. -2")
                    MathQuestion14 = input("Find the solution set: x/3 + x+6 = 1")
                    if MathQuestion14.lower() == "c":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                    
                    print("a. x^4 b. x^5 c. x^6 d. x^7")
                    MathQuestion15 = input("Simplify: x^2 + x^4")
                    if MathQuestion15.lower() == "c":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                    
                    print("a. x b. x^5 c. -x d. -x^5")
                    MathQuestion16 = input("x^3/x^2")
                    if MathQuestion16.lower() == "a":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")
                        
                    print("a. x^6 b. x^8 c. x^4 d. x^2 " )
                    MathQuestion17 = input("(x^4)^2")
                    if MathQuestion17.lower() == "":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ")    
                    
                    print("a. x^2 b. 1/x^2 c. x d. 0 " )
                    MathQuestion18 = input("(x^4)x^2/x^8")
                    if MathQuestion18.lower() == "":
                        mathscore= mathscore+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                        print(" ") 
                    
                    print("Your score is:",mathscore)
                    if mathscore <7:
                        print("It's either your not trying or you don't know algebra yet.")
                    elif mathscore <15:
                        print("Keep trying! Practice makes perfect! ")
                    elif mathscore >15:
                        print("Great job!")
                    elif mathscore >20:
                        print("Wow! You're a master at algebra!")
                    else:
                        print("how do you even get this message")
                    
                    
                else:
                    print(" ")
                    print("There seems to be a spelling mistake or that topic isn't supported yet.")
                    print(" ")
                print("Algebra")
                mathtopic = str(input("What topic do you want to be reviewed in?"))
                

            break
        elif subject.lower() == "Science": #This is for the Science Quiz
            print("Great Choice!")
        elif subject.lower() == "english": #This is for the english quiz
            print("Great choice!")
        elif subject.lower() == ("history", "social science"): #This is for the SocSci quiz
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
