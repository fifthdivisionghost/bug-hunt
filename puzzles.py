"""Short functions with one wrong line each. The bugs are there on purpose."""

PUZZLES = [
    {"title": "FizzBuzz never says FizzBuzz", "name": "fizzbuzz", "bug": 2,
     "code": ["def fizzbuzz(n):",
              "    if n % 3 == 0:",
              "        return 'Fizz'",
              "    if n % 5 == 0:",
              "        return 'Buzz'",
              "    return str(n)"],
     "fix": ["    if n % 15 == 0:", "        return 'FizzBuzz'", "    if n % 3 == 0:"],
     "why": "15 divides by 3, so it returns too early. Test the special case first.",
     "tests": [((9,), "Fizz"), ((10,), "Buzz"), ((7,), "7"), ((15,), "FizzBuzz")]},
    {"title": "Sum of 1 to n is too small", "name": "sum_to", "bug": 3,
     "code": ["def sum_to(n):",
              "    total = 0",
              "    for i in range(1, n):",
              "        total += i",
              "    return total"],
     "fix": ["    for i in range(1, n + 1):"],
     "why": "range() stops before its end value, so n itself is left out.",
     "tests": [((0,), 0), ((4,), 10), ((1,), 1)]},
    {"title": "The largest number is wrong", "name": "largest", "bug": 2,
     "code": ["def largest(numbers):",
              "    best = 0",
              "    for number in numbers:",
              "        if number > best:",
              "            best = number",
              "    return best"],
     "fix": ["    best = numbers[0]"],
     "why": "Starting at 0 fails when every number is negative.",
     "tests": [(([3, 9, 4],), 9), (([-5, -2, -8],), -2)]},
    {"title": "Counting digits misses a number", "name": "count_digits", "bug": 3,
     "code": ["def count_digits(n):",
              "    count = 0",
              "    while n > 0:",
              "        count += 1",
              "        n //= 10",
              "    return count"],
     "fix": ["    while n > 0 or count == 0:"],
     "why": "0 has one digit, but the loop never runs for it.",
     "tests": [((507,), 3), ((10,), 2), ((0,), 1)]},
    {"title": "Only the first item is checked", "name": "all_even", "bug": 5,
     "code": ["def all_even(numbers):",
              "    for number in numbers:",
              "        if number % 2 != 0:",
              "            return False",
              "        return True"],
     "fix": ["    return True"],
     "why": "The return is inside the loop, so the first even number ends it.",
     "tests": [(([2, 4],), True), (([1, 2],), False), (([2, 3],), False), (([],), True)]},
]


def fixed_code(puzzle):
    lines, i = puzzle["code"], puzzle["bug"] - 1
    return lines[:i] + puzzle["fix"] + lines[i + 1:]


def failures(puzzle, code):
    """Run the puzzle's tests on code. Return (arguments, expected, got) rows."""
    space = {}
    exec("\n".join(code), space)
    rows = []
    for arguments, expected in puzzle["tests"]:
        got = space[puzzle["name"]](*arguments)
        if got != expected:
            rows.append((arguments, expected, got))
    return rows
