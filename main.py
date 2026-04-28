#Write a program to check whether the student can take an exam or not. 
# Students will be allowed only in two conditions: If they have a medical 
# cause (‘Y’ for yes and ‘N’ for no). If yes, then they will be allowed. 
# If No, then check attendance If attendance is above 75, then allowed; otherwise, 
# not allowed.
med=str(input("Do you have a medical cause, Y for yes N for no: "))
if med=="Y":
    print("Yes you are allowed. go take the exam.")
elif med=="N":
    score=int(input("What is your attendance score?(in numbers): "))
    if score>75:
        print("Yes you are allowed. go take the exam.")
    else:
        print("You cannot take the exam go away.")
else:
    print("Please enter valid answer.")