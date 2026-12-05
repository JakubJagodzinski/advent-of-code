import re

from collections import deque


def load_buttons():
    with open("inputs/day5.txt", "rt") as file:
        return file.readline().strip().split()


PATTERNS = {
    "add": r'\[(\d+)\]',
    "multiply": r'\[\*(\d+)\]',
    "divide": r'\[/(\d+)\]',
    "replace": r'\[(\d+)->(\d+)\]',
    "oct": r'\[oct\]',
    "backspace": r'\[bksp\]'
}


def parse_command(command):
    for name, pattern in PATTERNS.items():
        match = re.fullmatch(pattern, command)

        if match:
            return name, match.groups()

    return None


def add(value, addend):
    return int(f"{value}{addend}")


def multiply(value, factor):
    return value * factor


def divide(value, divisor):
    return value // divisor


def to_oct(value):
    return int(str(oct(value))[2:])


def backspace(value):
    if value == 0:
        return 0

    result = str(value)[:-1]

    if result == '':
        return 0

    return int(result)


def replace(value, old, new):
    return int(str(value).replace(str(old), str(new)))


def execute_command(value, command_name, args):
    operations = {
        "add": lambda: add(value, int(args[0])),
        "multiply": lambda: multiply(value, int(args[0])),
        "divide": lambda: divide(value, int(args[0])),
        "replace": lambda: replace(value, int(args[0]), int(args[1])),
        "oct": lambda: to_oct(value),
        "backspace": lambda: backspace(value)
    }

    return operations[command_name]()


def generate_combinations(chars, n):
    result = []

    for length in range(1, n + 1):
        def backtrack(current):
            if len(current) == length:
                result.append(current.copy())
                return

            for char in chars:
                backtrack(current + [char])

        backtrack([])

    return result


def main():
    buttons = load_buttons()

    parsed_commands = {}
    for button in buttons:
        parsed_commands[button] = parse_command(button)

    results = set()

    buttons_combinations = generate_combinations(buttons, 3)
    for buttons_combination in buttons_combinations:
        result = 0

        for button in buttons_combination:
            name, args = parsed_commands[button]
            result = execute_command(result, name, args)

        results.add(result)

    print("PART ONE")
    print(sum(results))

    queue = deque([0])
    visited = {0}

    while queue:
        current = queue.popleft()

        for button in buttons:
            name, args = parsed_commands[button]
            new_state = execute_command(current, name, args)

            if new_state > 9_999:
                continue

            if new_state not in visited:
                visited.add(new_state)
                queue.append(new_state)

    print("PART TWO")
    print(sum(visited))


if __name__ == '__main__':
    main()
