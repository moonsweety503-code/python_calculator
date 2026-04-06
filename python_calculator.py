def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operation = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}
def calculator():
    num1 = float(input("Enter your first number?: "))

    for symbol in operation:
        print(symbol)
    should_continue = True
    while should_continue:
        operation_symbol = input("pick an operation: ")
        num2 = float(input("Enter your next number?: "))
        calculation = operation[operation_symbol]
        answer = calculation(num1,num2)
        print(f"{num1} {operation_symbol} {num2} = {answer}")
        if input(f"Type 'y' to continue calculating with {answer}, or type 'n' to start a new calculation:  ") == "y":
            num1 = answer
        else:
            should_continue = False
            calculator()
calculator()
