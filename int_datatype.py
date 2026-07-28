# Task 1: Calculate the sum of digits at even and odd positions

number = input("Enter a number: ")

even_position_sum = 0
odd_position_sum = 0

for index, digit in enumerate(number, start=1):
    if index % 2 == 0:
        even_position_sum += int(digit)
    else:
        odd_position_sum += int(digit)

print("\nResults")
print("Sum of digits at odd positions :", odd_position_sum)
print("Sum of digits at even positions:", even_position_sum)





# Task 2: Check whether all digits of a number are even

number = input("Enter a number: ")

all_even = True

for digit in number:
    if int(digit) % 2 != 0:
        all_even = False
        break

if all_even:
    print("All digits are even.")
else:
    print("Not all digits are even.")