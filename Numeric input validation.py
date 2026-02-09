userDecision = int(input("What year were you born? Enter year of birth: "))
currentYear = 2025
x = currentYear - int(userDecision)

# Numeric Input Validation
while True:
    if 1900<= userDecision <= 2011:
        print(f"you were born in {userDecision}, you are {x} years old")
        break
    else:
        print(f"What year were you born? {userDecision} Sorry, please enter a valid year.")
        break