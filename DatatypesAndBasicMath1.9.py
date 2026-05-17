
# user information
name = input("Please enter your name: ")
student_id = input("Please enter your student ID: ")

# enter two whole numbers
number1 = int(input("Please enter a whole number: "))
number2 = int(input("Please enter a different second whole number: "))

# calculations
multiplication = number1 * number2
addition = number1 + number2
average = (number1 + number2) / 2

# Display results
print(f"The result of {number1} times {number2} is: {multiplication:.2f}")
print(f"The result of {number1} plus {number2} is: {addition:.2f}")
print(f"The average of {number1} and {number2} is: {average:.2f}")

# Compare numbers
if number1 > number2:
    print("Number 1 is larger than Number 2")
elif number1 < number2:
    print("Number 1 is smaller than Number 2")
else:
    print("Both numbers are equal")

# Display user information
print(name)
print(student_id)
