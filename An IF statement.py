year = int(input("Enter the year you were born: "))
if year % 4 == 0: # calculates if the program was a leap year or not
    print("You were born in a leap year")
else:
    print("you were not born on a leap year")
bornIn = int(2005)
if bornIn == year: #determines if the inputted year is the same as 2005 or not
    print("you were born as the same year as me")
else:
    print("you weren't born the same year as me")