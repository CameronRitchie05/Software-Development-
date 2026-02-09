while True:
    userDecision = input("Are you sure you want to delete the record? Enter y or n: ")
    if userDecision.lower() == "n" :
        print("Record was not deleted")
        break
    elif userDecision.lower() == "y":
        print("Record was Deleted")
        break
    else:
        print("Sorry you must answer 'y' or 'n'")