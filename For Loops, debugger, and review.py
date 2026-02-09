Attempts = 3
for Attempts in range(0,3):
    userDecision = input("Enter Password:")
    if userDecision.lower() == "password123":
        print("Welcome")
        login = True
        break
    else:
        print(f"Incorrect Password: {Attempts}")
        Attempts -= 2

    print("Too many attempts, locked out of account")