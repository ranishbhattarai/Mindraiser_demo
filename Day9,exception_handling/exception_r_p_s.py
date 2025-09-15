while True:
    user1=input("USer1, Enter your choice(s/p/r):").lower()
    user2=input("USer2, Enter your choice(s/p/r):").lower()
    try:
        if user1==user2:
            print("Tie")
        elif user1=='s' and user2=='p':
            print("User1 Win")
        elif user1=='s' and user2=='r':
            print("User2 Win")
        elif user1=='p' and user2=='r':
            print("User1 Win")
        elif user1=='p' and user2=='s':
            print("User2 Win")
        elif user1=='r' and user2=='s':
             print("User1 Win")
        elif user1=='r' and user2=='p':
            print("User2 Win")
        else:
            print("Invalid input. Please enter s, p, or r.")
            continue
    except:
        print("An error occurred. Please try again.")

    continue_game = input("Do you want to continue playing? (yes/no): ")
    if continue_game.lower()=="no":
        break
