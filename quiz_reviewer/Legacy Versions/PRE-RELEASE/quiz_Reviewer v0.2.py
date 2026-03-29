'''
Ideas:                          IMPORTANT TO REMEMBER:
Add Difficulty Adjuster         subject = the subject  
Add Main menu                   (subject)topic = the topic being used
Add Subject Lessons

'''
'''
FORMAT FOR THE QUESTIONS:
print("put here choices or response")
subjectquestion = input("put here question number & question")
if subjectquestion.lower() == "letter of the correct answer":
    subjectscore = subjectscore+1
    print("Correct!")
else:
    print("Wrong!")
    print(" ")
'''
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
print(" ")
if subject.lower() == "STOP": #Quits the application if you type STOP"
    quit()
else:
    while subject: #Maybe add difficulty adjuster sometime in the future?
        if subject.lower() == "math":  # This is the math test
            print("Topics: Algebra")
            mathtopic = str(input("Please choose a topic from the ones above. Type BACK if you want to pick another subject."))
            while mathtopic: 
                if mathtopic.lower() == "algebra":
                    print(" ")
                    print("This exam is worth 25 items")
                    print("This exam also covers the topics of algebra such as simplifying expressions, solving expressions and laws of exponents")
                    print(" ")
                    score = int(0)
                    print("a. a letter with a fixed value b. a letter the represents a number c. a solution d. a mathematical symbol") #Question 1
                    MathQuestion = input("1. What is a Variable? ")
                    if MathQuestion.lower() == "b":
                        score = score+1
                        print("Correct!")
                    else: 
                        print("Wrong! The answer was b.")
                    print(" ")

                    print("a. Numerical Coefficient b. Algebraic Coefficient c. Constant d. Variable") # Question 2
                    MathQuestion = input("2. What is 2 in 2x? ")
                    if MathQuestion.lower() == "a":
                        score = score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                    print("a. Numerical Coefficient b. Algebraic Constant c. Variable d. Constant")
                    MathQuestion = input("3. What is 9 in 8x + 9 ")
                    if MathQuestion == "d":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                        
                    print("a. Numerical Coefficient b. Algebraic Constant c. Variable d. Constant")
                    MathQuestion = input("4. What is x in 2 + x + 3y?")
                    if MathQuestion.lower() == "c":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                    #this is line 67 so this should not have code
                    print("a. 2x b. 0 c. 4x d. 5x")
                    MathQuestion = input("5. Simpify: 2x - 3x + x")
                    if MathQuestion.lower() == "b":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                        
                    print("a. 4 b. 5 c. 6 d. 7")
                    MathQuestion = input("6. What is the solution set of: x+9=15")
                    if MathQuestion.lower() == "c":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                    
                    print("a. 16 b. 17 c. 18 d. 19")
                    MathQuestion = input("7. Evaluate 4x+2 if x = 4")
                    if MathQuestion.lower() == "c":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                        
                    print("a. 1 b. 2 c. 3 d. 4")
                    MathQuestion = input("8. What is the solution set of: 5y = 20?")
                    if MathQuestion.lower() == "d":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                        
                    print("a. 3 b. 6 c. 9 d. 12" )
                    MathQuestion = input("9. Find the solution set for: 3x + 2 = 11")
                    if MathQuestion.lower() == "a":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                        
                    print("a. 2. b. 5 c. 7 d. 10 ")
                    MathQuestion = input("10. Find the solution set for: 2x - 3 = 7")
                    if MathQuestion.lower() == "b":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                        
                    print("a. 3x + 4 b. 3x + 12 c. x+4 d. x+12 ")
                    MathQuestion = input("11. Simplify 3(x+4)")
                    if MathQuestion.lower() == "b":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                    
                    print("a. x^2 + 25 b. x^2 - 25 c. x^2 + 10 d. x^2 - 10")
                    MathQuestion = input("13. Expand: (x+5)(x-5)")
                    if MathQuestion.lower() == "b":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                    
                    print("a. x² + 6x - 5 b. x² - 6x + 5 c. x² - 6x - 5 d. x² + 6x + 5")
                    MathQuestion = input("14. Expand: (x+5)(x+1)")
                    if MathQuestion.lower() == "d":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                        
                    print("a. 23 b. 26 c. 29 d. 32")
                    MathQuestion = input("15. Evaluate: 3x+23-2y = 25 when x = 2 y = 3")
                    if MathQuestion.lower() == "a":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                    
                    print("a. 1 b. -1 c. 2 d. -2")
                    MathQuestion = input("16. Find the solution set: x/3 + x+6 = 1")
                    if MathQuestion.lower() == "c":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                    
                    print("a. x^2 b. x^6 c. x^2 + x^4 d.x^2 - x^4 ")
                    MathQuestion = input("17. Simplify: x^2 + x^4")
                    if MathQuestion.lower() == "c":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                    
                    print("a. x b. x^5 c. -x d. -x^5")
                    MathQuestion = input("18. x^3/x^2")
                    if MathQuestion.lower() == "a":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")
                        
                    print("a. x^6 b. x^8 c. x^4 d. x^2 " )
                    MathQuestion = input("19. (x^4)^2")
                    if MathQuestion.lower() == ("b", " b", "b "):
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")    
                    
                    print("a. x^2 b. 1/x^2 c. x^-2 d. 0 " )
                    MathQuestion = input("20. (x^4)x^2/x^8 in its SIMPLEST from")
                    if MathQuestion.lower() == "b":
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ") 
                    
                    print("a. 1 b. 0 c. x d. undefined " )
                    MathQuestion = input("21. x^0 assuming if x ≠ 0")
                    if MathQuestion.lower() == ("a"," a","a "):
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ") 

                    print("a. 3x b. 18x^5 c. 2x d. 9x^5  ")
                    MathQuestion = input("22. Simplify fully: 6x^3/3x^2 ")
                    if MathQuestion.lower() == ("c"," c","c "):
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")

                    print("a. 80x^4y^4 b. 80x^4y^-4 c. 18x^4y^4 d. 18x^3y^4  " )
                    MathQuestion = input("23. (8x^3y)(10xy^3)  ")
                    if MathQuestion.lower() == ("a"," a","a "):
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ") 

                    print("a. 0 b. 1 c. x d. -x " )
                    MathQuestion = input("24. [(100x^3y)(10xy)]^0  ")
                    if MathQuestion.lower() == ("b"," b","b "):
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")   
                    
                    print("a. 0 b. 1 c. x d. -x " )
                    MathQuestion = input("25. [(100x^3y)(10xy)]0  ")
                    if MathQuestion.lower() == ("a"," a","a "):
                        score= score+1
                        print("Correct!")
                    else: 
                        print("Wrong!")
                    print(" ")   
                                        
                    print("Your score is:",score)
                    if score <7:
                        print("It's either your not trying or you don't know algebra yet.")
                    elif score <15:
                        print("Keep trying! Practice makes perfect! ")
                    elif score >15:
                        print("Great job!")
                    elif score >20:
                        print("Wow! You're a master at algebra!")
                    elif score == 25:
                        print("uh huh")
                    else:
                        print("how do you even get this message")
                    print(" ")
                    break
                elif mathtopic.lower() == "back":
                    print("Math, Science, English, History")
                    subject = str(input("Please pick a subject from the choices above. Type STOP if you want to close the application. "))
                    break   
                else:
                    print(" ")
                    print("There seems to be a spelling mistake or that topic isn't supported yet.")
                    print(" ")
                print("Topics: Algebra")
                mathtopic = str(input("Please choose a topic from the ones above. Type BACK if you want to choose another subject."))
                break
                
        elif subject.lower() == "science": #This is for the Science Quiz
            print(" ")
            print("Topics: Chemistry, Biology, Physics")
            sciencetopic = str(input("Please choose a topic from the ones above. Type BACK if you want to choose another subject. "))

            while sciencetopic.lower():
                if sciencetopic.lower() == "physics":
                    print("This exam is worth 25 points.")
                    
                    break
                elif sciencetopic.lower() == "biology":
                    print("This exam is worth 25 points.")
                    break
                elif sciencetopic.lower() == "chemistry":
                    print("This exam is worth 25 points.")
                    break
                elif sciencetopic.lower() == "back":                    
                    print(" ")
                    print("Math, Science, English, History")
                    subject = str(input("Please pick a subject from the choices above. Type STOP if you want to close the application. "))
                    break
                else: 
                    print(" ")
                    print("There seems to be a spelling mistake or that topic isn't supported yet.")
                    print(" ")                    
                    print("Topics: Chemistry, Biology, Physics")
                    subject = str(input("Please choose a topic from the ones above. Type BACK if you want to choose another subject. "))
                    break 
            
        elif subject.lower() == "english": #This is for the english quiz
            print(" ")
            print("Topics: Grammar, Essay Writing, Literature")
            englishtopic = str(input("Please choose a topic from the ones above. Type BACK if you want to choose another subject. "))

            while englishtopic.lower(): 
                if englishtopic.lower() == "grammar": 
                    print("This exam is worth 25 points.")
                    print("This exam covers parts of speech, sentence structure and punctuation.")
                    score = int(0)
                    print(" ")
                    
                    print("a. Noun b. Verb c. Adjective d. Adverb")
                    EnglishQuestion = input("1. What part of speech shows action or state of being? ")
                    if EnglishQuestion.lower() == ("b"," b","b "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. Noun b. Verb c. Adjective d. Adverb")
                    EnglishQuestion = input("2. What part of speech describes nouns and pronouns? ")
                    if EnglishQuestion.lower() == ("c"," c","c "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")
                    
                    print("a. Noun b. Verb c. Adjective d. Adverb")
                    EnglishQuestion = input("3. What part of speech modifies verbs, adjectives and adverbs?")
                    if EnglishQuestion.lower() == ("d"," d","d "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. Noun b. Verb c. Adjective d. Adverb")
                    EnglishQuestion = input("4. What part of speech is the word 'Moving' part of?")
                    if EnglishQuestion.lower() == ("b"," b","b "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")
                        
                    print("a. Noun b. Verb c. Adjective d. Adverb")
                    EnglishQuestion = input("5. What part of speech is the word 'Table' part of? ")
                    if EnglishQuestion.lower() == ("a"," a","a "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")
                    
                    print("a. brown b. fox c. jumping d. delight")
                    EnglishQuestion = input("6. Identify the noun in the sentence: The brown fox is jumping with delight.")
                    if EnglishQuestion.lower() == ("b"," b","b "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. brown b. fox c. jumping d. delight")
                    EnglishQuestion = input("7. Identify the adverb in the sentence from Question #6. ")
                    if EnglishQuestion.lower() == ("d"," d","d "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. Nicole b. bag c. shining. d. walks e. stage")
                    EnglishQuestion = input("8. Identify the adjective in the sentence: Nicole's bag is shining as she walks across the stage. ")
                    if EnglishQuestion.lower() == ("c"," c","c "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. Nicole b. bag c. shining. d. walks e. stage")
                    EnglishQuestion = input("9. Identify the verb in the sentence from Question #8 ")
                    if EnglishQuestion.lower() == ("d"," d","d "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. ! b. ?! c. , d. !!")
                    EnglishQuestion = input("10. What punctuation is used to show strong expressions? ")
                    if EnglishQuestion.lower() == ("a"," a","a "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. ! b. ? c. . d. !!")
                    EnglishQuestion = input("11. What punctuation is used to show abbreviations? ")
                    if EnglishQuestion.lower() == ("c"," c","c "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. , b. ? c. ; d. :")
                    EnglishQuestion = input("12. What punctuation is used to show choices? ")
                    if EnglishQuestion.lower() == ("d"," d","d "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. , b. ? c. : d. ; ")
                    EnglishQuestion = input("13. What punctuation is used to connect two independent clauses? ")
                    if EnglishQuestion.lower() == ("d"," d","d "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. ! b. . c. , d. ?")
                    EnglishQuestion = input("14. Complete the sentence: 'Wow! What a serve_' ")
                    if EnglishQuestion.lower() == ("b"," b","b "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. ! b. . c. ; d : ")
                    EnglishQuestion = input("15. Complete the sentence: 'Here are the topics you can choose_ Algebra and Geometry.'")
                    if EnglishQuestion.lower() == ("d"," d","d "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. brown fox b. fox c. the brown fox d. the brown ")
                    EnglishQuestion = input("16. What is the subject of the sentence: 'The brown fox is jumping with delight'?  ")
                    if EnglishQuestion.lower() == ("b"," b","b "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. is jumping b. jumping c. jumping with d. is ")
                    EnglishQuestion = input("17. What is the predicate of the sentence: 'The brown fox is jumping with delight'?  ")
                    if EnglishQuestion.lower() == ("b"," b","b "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. John b. John's c. John's mother d. mother")
                    EnglishQuestion = input("18. What is the subject of the sentence: 'While captured, John's mother was trying to find many ways to escape.'?  ")
                    if EnglishQuestion.lower() == ("c"," c","c "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. was trying to find many ways to escape b. was trying to find many ways to escape. c. trying to find many ways to escape d. mother was trying to find many ways to escape")
                    EnglishQuestion = input("19. What is the predicate of the sentence: 'While captured, John's mother was trying to find many ways to escape.'?  ")
                    if EnglishQuestion.lower() == ("a"," a","a "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. the diploma b. Katano c. Principal Zamora d. none ")
                    EnglishQuestion = input("20. What is the direct object of the sentence: 'During graduation, Principal Zamora gave the diploma to Katano.'?  ")
                    if EnglishQuestion.lower() == ("a"," a","a "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. the diploma b. Katano c. Principal Zamora d. none ")
                    EnglishQuestion = input("21. What is the indirect object of the sentence: 'During graduation, Principal Zamora gave the diploma to Katano.'?  ")
                    if EnglishQuestion.lower() == ("b"," b","b "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. Claude b. tropthy c. awarded Claude d. none ")
                    EnglishQuestion = input("22. What is the direct object of the sentence: 'After the match, Gemini awarded Claude with a trophy.'?  ")
                    if EnglishQuestion.lower() == ("a"," a","a "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. Claude b. tropthy c. awarded Claude d. none ")
                    EnglishQuestion = input("23. What is the indirect object of the sentence: 'After the match, Gemini awarded Claude with a trophy.'?  ")
                    if EnglishQuestion.lower() == ("d"," d","d "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. 10,000$ b. Claude c. 10,000$ to d. to Claude ")
                    EnglishQuestion = input("24. What is the direct object of the sentence: 'After the match, Gemini gave away 10,000$ to Claude.'?  ")
                    if EnglishQuestion.lower() == ("a"," a","a "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")

                    print("a. 10,000$ b. Claude c. 10,000$ to d. to Claude ")
                    EnglishQuestion = input("25. What is the indirect object of the sentence: 'After the match, Gemini gave away 10,000$ to Claude.'?  ")
                    if EnglishQuestion.lower() == ("b"," b","b " "):
                        score=score+1
                        print("Correct!")
                    else:
                        print("Wrong!")
                    print(" ")



                    print("Your score is:",score)
                    if score <7:
                        print("It's either your not trying or you just spammed the enter key")
                    elif score <15:
                        print("Keep trying! Practice makes perfect! ")
                    elif score >15:
                        print("Great job!")
                    elif score >20:
                        print("Wow! You're a master at algebra!")
                    elif score == 25:
                        print("uh huh")
                    else:
                        print("how do you even get this message")
                    print(" ")
                                      
        
                    break
                elif englishtopic.lower() == ("essay writing", "essaywriting", "essay_writing"):
                    print("This exam is worth 25 points.")
                    break
                elif englishtopic.lower() == "back":
                    print(" ")
                    print("Math, Science, English, History")
                    subject = str(input("Please pick a subject from the choices above. Type STOP if you want to close the application. "))
                    break
                
                else:
                    print(" ")
                    print("There seems to be a spelling mistake or that topic isn't supported yet.")
                    print(" ")
                    print("Topics: Grammar, Literature")
                    englishtopic = str(input("Please choose a topic from the ones above. Type BACK if you want to choose another subject. "))
                    break    
        
        elif subject.lower() == ("history", "social science"): #This is for the SocSci quiz
            print(" ")
            pass #Replace with topics later
            historytopic = str(input("Please choose a topic from the ones above."))

            while historytopic.lower():
                pass #Add code for SocSci topics here
        
        else: #If the user inputs the text incorrectly, this shows up then user chooses a subject again
            print(" ")
            print(
                "There seems to be a spelling mistake or that subject isn't supported yet."
            )
            print(" ")
            subject = str(input("Please pick another subject: Math, Science, English or History"))