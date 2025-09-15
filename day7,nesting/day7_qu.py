# get mark from user
# check if the mark is greater than 50:
   # then check if mark is greater than or equal to 80: print "Grade A"
   # else check if mark is between 65 and 79, print"Grade B"
   # else print "Grade C"
# if mark is less than 50 print "Fail"

marks=int(input("Enter your marks: "))
if marks > 50:
    if marks >= 80:
        print("Grade A")
    elif marks >=65 and marks <=79:
        print("Grade B")
    else:
        print("Grade C")
else:
    print("Fail")