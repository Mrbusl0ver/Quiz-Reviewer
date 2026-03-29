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
from memory import algebraexam, grammarexam


#defining fuctions
def spellingmistake(): #This is for when the user commits a spelling mistake.
    print(" ")
    print("There seems to be a spelling mistake or that topic isn't supported yet.")
    print(" ")
    print("Topics:",topics)
    
def resubject(): #This is for when the user types: "BACK" and wants to choose another subject.
    print("Math, Science, English, History")
    subject = str(input("Please pick a subject from the choices above. Type STOP if you want to close the application. "))
    


print("______    ______     ______      ________________        ______    ______     ______ ")
print("|     |   |     |   |      |     |  ____________ |       |     |   |     |   |      |")
print("|     |___|     |___|      |     | |           | |       |     |___|     |___|      |")
print("|                          |     | |___________| |       |                          |")
print("|__________________________|     |_______________|       |__________________________|")
print("Hi!")
start = input("Start the application?(Y/N) ")
if start.lower() in ("y", "yes", " yes"):
    print("Ok! Let's start!")
else:
    print("Ok, bye.")
    quit()  # Prompts the user if they want to play the quiz

print("Math, Science, English, History")
subject = str(input("Please pick a subject from the choices above. Type STOP if you want to close the application. "))

print(" ")
if subject.lower() == "STOP": #Quits the application if you type STOP"
    quit()
else:
    while subject: #Maybe add difficulty adjuster sometime in the future?
        if subject.lower() == "math":  # This is the math test
            topics = "Algebra"
            print(topics)
            topic = str(input("Please choose a topic from the ones above. Type BACK if you want to pick another subject."))
            while topic.lower(): 
                if topic.lower().strip() == "algebra":
                    algebraexam()
                    break
                elif topic.lower() == "back":
                    print("Math, Science, English, History")
                    subject = str(input("Please pick a subject from the choices above. Type STOP if you want to close the application. "))
                    break
                else:
                    spellingmistake()
                    topic = str(input("Please choose a topic from the ones above. Type BACK if you want to pick another subject."))   
                    break 
                
            
        elif subject.lower() == "science": #This is for the Science Quiz
            print(" ")
            topics = ("Biology ","Chemistry ","Physics")
            print(topics)
            sciencetopic = str(input("Please choose a topic from the ones above. Type BACK if you want to choose another subject. :"))

            while sciencetopic.lower() != "back":
                if sciencetopic.lower() == "physics":
                    print("This exam is worth 25 points.")
                    print("This exam covers topics from physics such as Measurements and Basic Kinematics.")

                    break
                elif sciencetopic.lower() == "biology":
                    print("This exam is worth 25 points.")
                    break
                elif sciencetopic.lower() == "chemistry":
                    print("This exam is worth 25 points.")
                    break
                elif sciencetopic.lower() == "back":                    
                    print("Math, Science, English, History")
                    subject = str(input("Please pick a subject from the choices above. Type STOP if you want to close the application. "))
    

                    break
                else: 
                    spellingmistake() 
                    sciencetopic = str(input("Please choose a topic from the ones above. Type BACK if you want to choose another subject. ")) 
            
        elif subject.lower() == "english": #This is for the english quiz
            print(" ")
            print("Topics: Grammar, Essay Writing, Literature")
            topic = str(input("Please choose a topic from the ones above. Type BACK if you want to choose another subject. "))

            while topic.lower() != "back": 
                if topic.lower().strip() == "grammar": 
                    grammarexam() 
                    break
                elif topic.lower() == ("essay writing", "essaywriting", "essay_writing"):
                    print("This exam is worth 25 points.")
                    break
                elif topic.lower() == "back":
                    print("Math, Science, English, History")
                    subject = str(input("Please pick a subject from the choices above. Type STOP if you want to close the application. "))
                    break              
                else:
                    spellingmistake()
                    topic = str(input("Please choose a topic from the ones above. Type BACK if you want to choose another subject. "))    
        
        elif subject.lower() == ("history", "social science"): #This is for the SocSci quiz
            print(" ")
            pass #Replace with topics later
            break
            topic = str(input("Please choose a topic from the ones above."))

            while topic.lower():
                pass #Add code for SocSci topics here
        
        else: #If the user inputs the text incorrectly, this shows up then user chooses a subject again
            print(" ")
            print("There seems to be a spelling mistake or that topic isn't supported yet.")
            print(" ")
            subject = str(input("Please pick another subject: Math, Science, English or History"))