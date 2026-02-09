# Add your name here
# Add your student ID here

import random
import matplotlib.pyplot as plt

# 1) Change myID to your own student ID. This must be your student ID.
myID = "2504630"

# 2) User input validation

# Complete the user validation here.
#The snipet should ask for an integer until the entered number is larger than 50

while True:
    varCount = int(input("Enter an integer (>= 50): "))
    if varCount >= 50:
        print(f"{varCount} is larger than 50")
        break
    else:
        print(f"{varCount} is smaller than 50 please enter a number larger than 50.")

# 3) randSeedNum
s_d = sum(int(d) for d in myID)
# Identify any errors and explain how the variable s_d is calculated
random.seed(s_d)
print(f"Task 4: ", varCount)

# 4) random list creation
data = [random.randint(1, 200) for _ in range(varCount)]


# compute the sum of data
sum = sum(data)




#compute the mean of data
mean = sum / varCount



#Compute the minimum and maximum of data
min = min(data)
max = max(data)
# add your code/response here

# print the results
print (f"Sum: {sum}, Mean: {mean: .2f}, Min: {min}, Max: {max}")

# Plot a histogram of data
plt.hist(data)
plt.show()
#short commentary (in code comment or Markdown)

