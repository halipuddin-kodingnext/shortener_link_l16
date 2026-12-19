# error handling is a crucial aspect of programming that involves anticipating, detecting,
# and responding to errors or exceptions that may occur during the execution of a program.

# for example
user_input = input("Enter a number: ")
print("-" * 35)

try:
    # Attempt to convert the user input to an integer
    number = int(user_input)
    print(f"You entered the number: {number}")
except ValueError:
    print("You are not entered number, try again!")
