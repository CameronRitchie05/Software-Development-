def calculate_mean():
    total = 0.0
    count = 0
    print("Enter numbers to calculate the mean. Enter -1 to stop.")

    while True:
        try:
            # Take user input
            user_input = float(input("Enter a number: "))

            # Check for sentinel value to break the loop
            if user_input == -1:
                break

            # Add valid input to total and increment count
            total += user_input
            count += 1

        except ValueError:
            print("Invalid input. Please enter a numerical value.")

    # Calculate and return mean if valid numbers were entered
    if count > 0:
        mean = total / count
        print(f"Mean: {mean}")
    else:
        print("No valid numbers were entered.")


# Execute the function
calculate_mean()

