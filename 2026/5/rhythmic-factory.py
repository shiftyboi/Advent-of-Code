import sys


def process_button(number: int, button: str) -> int:
    match button:
        case button if len(button) == 1: # Append
            return int(str(number) + button[0])
        case button if button[0] == "*": # Multiply
            return number * int(button[1])
        case button if button[0] == "/": # Divide
            return number // int(button[1])
        case button if button[1:3] == "->": # Replace
            return int(str(number).replace(button[0], button[3]))
        case button if button == "oct": # Octal
            return int(oct(number)[2:])
        case button if button == "bksp": # Backspace
            return int(str(number)[:-1]) if str(number)[:-1] else 0
        case button if button == "nil":
            return number
        case _:
            raise ValueError(f"String {button} could not be identified")


def part1(buttons):
    found = set()
    for operation_1 in buttons:
        for operation_2 in buttons:
            for operation_3 in buttons:
                number = 0
                number = process_button(number, operation_1)
                number = process_button(number, operation_2)
                number = process_button(number, operation_3)
                found.add(number)

    return sum(found)


def part2(buttons : list[str]) -> int:
    queue = [0]
    found = set()

    while len(queue) != 0:
        number = queue.pop(-1)
        for button in buttons:
            new_number = process_button(number, button)
            if new_number not in found and len(str(new_number)) <= 4:
                found.add(new_number)
                queue.append(new_number)

    return sum(found)

with open(sys.argv[1]) as f:
    buttons = [button[1:-1] for button in f.read().strip().split(" ")]
    buttons.append("nil") # Add a nil operation to allow paths shorter than 3 operations

print(part1(buttons))
print(part2(buttons))
