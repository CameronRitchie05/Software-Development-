userFilename = input("Please enter a filename: ")
cleanName = userFilename.strip().title().lower()

if not cleanName.endswith(".txt"): # determines what the safe filename to use is
    cleanName = cleanName + ".txt"
finalFilename = cleanName.replace("","_")
print(f"The safe filename to use is: {finalFilename}")