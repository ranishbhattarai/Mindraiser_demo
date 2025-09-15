# Q2. Exam Mark Analysis
# get exam mark from user(1-100)
# if mark is greater 90 and less 100 then print "Excellent"
# if mark is greater 80 and less 90 then print "Very Good"
# if mark is greater than 70 and less than 80 then print "Good"
# if mark is greater than 60 and less than 70 then print "Fair"
# if mark is greater than 50 and less than 60 then print "Better"
# if mark is greater than 40 and less than 50 then print "Passed"
# if mark is less than 40 print "Failed."
mark=int(input("Enter your exam marks(1-100): "))
if mark >= 90 and mark < 100:
    print("Excellent")
elif mark >= 80 and mark < 90:
    print("Very Good")
elif mark >=70 and mark < 80:
    print("Good")
elif mark >=60 and mark < 70:
    print("Fair")
elif mark >=50 and mark < 60:
    print("Better")
elif mark >=40 and mark < 50:
    print("Passed")
elif mark < 40:
    print("Failed")