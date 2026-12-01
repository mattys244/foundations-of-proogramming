def check_number(number):
    if number < 0:
        return f"Number {number} is negative"
    elif number == 0:
        return "Number is 0"
    return f"Number {number} is positive"

print(check_number(5))


def check_number(number):
    if number > 0:
        return f"Number {number} is positive"
    if number < 0:
        return f"Number {number} is negative"
    return "Number is 0"

print(check_number(5))
