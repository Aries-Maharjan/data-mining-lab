# Initialize sum
total_sum = 0

# Start an infinite loop
while True:
    # Get input from user
    num = int(input("Enter a number (-1 to stop): "))

    # Check if the entered number is -1
    if num == -1:
        break

    # Add the number to the total sum
    total_sum += num

# Print the sum of all numbers
print("The sum of all numbers (excluding -1) is:", total_sum)