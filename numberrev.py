def read_number():
    while True:
        num = input("Enter a number with at least 4 digits: ")
        if num.isdigit() and len(num) >= 4:
            return int(num)
        else:
            print("least 4 digits.")


def reverse_number(number):
    reversed_num = 0

    while number > 0:
        digit = number % 10       # Get the last digit
        reversed_num = reversed_num * 10 + digit
        number = number // 10       # Remove the last digit
    return reversed_num

# Main program
number = read_number()
reversed_num = reverse_number(number)

print("Original number:", number)
print("Reversed number:", reversed_num)
