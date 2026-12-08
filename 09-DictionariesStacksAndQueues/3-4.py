def decimal_to_binary(number: int) -> str:
    if number < 0:
        raise ValueError("Please enter a natural number (0 or greater).")

    stack = [] 

    print(f"{'Division':<16}Remainder")

    if number == 0:
        print(f"{'0 / 2 = 0':<16}0")
        stack.append(0)
    else:
        current = number
        while current > 0:
            quotient = current // 2   
            remainder = current % 2   

            print(f"{f'{current} / 2 = {quotient}':<16}{remainder}")

            stack.append(remainder)   
            current = quotient        

    binary_digits = []
    while stack:
        binary_digits.append(str(stack.pop()))

    binary_result = "".join(binary_digits)

    print(f"Natural number: {number}")
    print(f"Binary number: {binary_result}")

    return binary_result


if __name__ == "__main__":
    try:
        user_input = int(input("Enter a natural number: "))
        decimal_to_binary(user_input)
    except ValueError as error:
        print(f"Invalid input: {error}")
 