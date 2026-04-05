def a_and_b(a,b):
     if a==1:
        prob_student=0.3
        if b==1:
            prob_dining=0.75
        else:
            prob_dining=0.25
        print("Probability Of a Given b:", prob_dining)

     if a==2:
        prob_student=0.7
        if b==1:
            prob_dining=0.6
        else:
            prob_dining=0.4
        print("Probability Of a Given b:", prob_dining)

     prob_a_and_b = prob_student * prob_dining
     return round(prob_a_and_b,3)

print("Check The Probability Of Any Event Occuring. First Enter Your Choices !.")
print("Is The Student A Freshman? \n 1.Yes \n2. No")
a=int(input("Enter your choice(1/2):"))
print("Is student eating in dining hall? \n1. Yes \n2. No")
b = int(input("Enter your choice (1/2):"))
print("Here is the probaility of both the events occuring :", a_and_b(a,b))