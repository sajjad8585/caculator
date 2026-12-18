
import re


# Operator priorities
def priority(operator):
    if operator == "+" or operator == "-":
        return 1
    elif operator == "*" or operator == "/":
        return 2
    elif operator == "^":
        return 3
    return 0


# Convert Infix to Postfix
def infix_to_postfix(expression):

    tokens = re.findall(r"\d+(?:\.\d+)?|[()+\-*/^]", expression)

    if "".join(tokens) != expression.replace(" ", "").replace("\t", ""):
        raise ValueError("Invalid character in expression")

    stack = []
    postfix = []
    expect_operand = True

    for token in tokens:

        if re.fullmatch(r"\d+(?:\.\d+)?", token):

            if not expect_operand:
                raise ValueError("Invalid expression")

            postfix.append(token)
            expect_operand = False

        elif token == "(":

            if not expect_operand:
                raise ValueError("Invalid expression")

            stack.append(token)

        elif token == ")":

            if expect_operand:
                raise ValueError("Invalid expression")

            while stack and stack[-1] != "(":
                postfix.append(stack.pop())

            if not stack:
                raise ValueError("Mismatched parentheses")

            stack.pop()
            expect_operand = False

        else:

            if expect_operand:
                raise ValueError("Invalid expression")

            while (stack and stack[-1] != "(" and
                   (priority(stack[-1]) > priority(token) or
                    (priority(stack[-1]) == priority(token)
                     and token != "^"))):

                postfix.append(stack.pop())

            stack.append(token)
            expect_operand = True

    if expect_operand:
        raise ValueError("Invalid expression")

    while stack:

        if stack[-1] == "(":
            raise ValueError("Mismatched parentheses")

        postfix.append(stack.pop())

    return postfix


# Convert Postfix to Prefix
def postfix_to_prefix(postfix):

    stack = []

    for token in postfix:

        if token in ["+", "-", "*", "/", "^"]:

            if len(stack) < 2:
                raise ValueError("Invalid expression")

            right = stack.pop()
            left = stack.pop()

            result = token + " " + left + " " + right

            stack.append(result)

        else:
            stack.append(token)

    if len(stack) != 1:
        raise ValueError("Invalid expression")

    return stack[0]


# Calculate Postfix expression
def calculate_postfix(postfix):

    stack = []

    for token in postfix:

        if token in ["+", "-", "*", "/", "^"]:

            if len(stack) < 2:
                raise ValueError("Invalid expression")

            b = stack.pop()
            a = stack.pop()

            if token == "+":
                result = a + b

            elif token == "-":
                result = a - b

            elif token == "*":
                result = a * b

            elif token == "/":

                if b == 0:
                    raise ZeroDivisionError("Cannot divide by zero")

                result = a / b

            elif token == "^":
                result = a ** b

            stack.append(result)

        else:
            stack.append(float(token))

    if len(stack) != 1:
        raise ValueError("Invalid expression")

    return stack[0]


# Main program
def main():

    while True:

        print("\n===== Calculator =====")
        print("1. Calculate expression")
        print("2. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            expression = input("Enter an Infix expression: ")

            try:

                postfix = infix_to_postfix(expression)

                prefix = postfix_to_prefix(postfix)

                result = calculate_postfix(postfix)

                print("\nInfix:  ", expression)
                print("Postfix:", " ".join(postfix))
                print("Prefix: ", prefix)
                print("Result: ", result)

            except (ValueError, ZeroDivisionError, OverflowError) as error:

                print("Error:", error)

        elif choice == "2":
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")


main()
