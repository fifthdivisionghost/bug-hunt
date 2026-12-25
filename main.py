import puzzles


def read_line_number(limit):
    while True:
        try:
            number = int(input("Which line is wrong? "))
        except ValueError:
            print("Enter a line number.")
            continue
        if 1 <= number <= limit:
            return number
        print(f"Choose from 1 to {limit}.")


def play(puzzle):
    """Return the points won: 2 on the first try, 1 on the second, then 0."""
    print(f"\n=== {puzzle['title']} ===")
    for number, line in enumerate(puzzle["code"], start=1):
        print(f"{number} | {line}")
    for arguments, expected, got in puzzles.failures(puzzle, puzzle["code"]):
        shown = ", ".join(repr(a) for a in arguments)
        print(f"\n{puzzle['name']}({shown}) gave {got!r}, expected {expected!r}")
    points = 0
    for value in (2, 1):
        if read_line_number(len(puzzle["code"])) == puzzle["bug"]:
            print("Found it!")
            points = value
            break
        print("Not that line.")
    print(puzzle["why"])
    print("Fix:", *puzzle["fix"], sep="\n")
    return points


def main():
    score = 0
    for done, puzzle in enumerate(puzzles.PUZZLES, start=1):
        score += play(puzzle)
        print(f"\nScore: {score}/{done * 2}")
        if done < len(puzzles.PUZZLES):
            if input("Enter for the next bug, q to quit: ").strip() == "q":
                break


if __name__ == "__main__":
    main()
