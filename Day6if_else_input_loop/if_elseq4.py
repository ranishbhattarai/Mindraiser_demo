# Q3. Sessior, Paper, Rock
# Ask user1 for input(s/p/r)
# Ask user2 for input(s/p/r)
# if user1 and user2 input is equal print "Tie"
# if user1 is S and user2 is P, print "USer1 win"
# if user1 is S and user2 is R, print "USer2 win"
# if user1 is P and user2 is S, print "USer2 win"
# if user1 is P and user2 is R, print "USer1 win"
# if user1 is R and user2 is P, print "USer2 win"
# if user1 is R and user2 is S, print "USer1 win"

user1=input("USer1, Enter your choice(s/p/r):").lower()
user2=input("USer2, Enter your choice(s/p/r):").lower()
if user1==user2:
    print("Tie")
elif user1=='s' and user2=='p':
    print("User1 Win")
elif user1=='s' and user2=='r':
    print("User2 Win")
elif user1=='p' and user2=='r':
    print("User1 Win")
elif user1=='p' and user2=='s':
    print("USer2 Win")
elif user1=='r' and user2=='s':
    print("USe1 Win")
elif user1=='r' and user2=='p':
    print("User2 Win")

