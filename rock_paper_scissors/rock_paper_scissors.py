import random

DEFAULT_OPTIONS = ["rock", "paper", "scissors"]


def load_rating(player_name, filename="rating.txt"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split()
                if len(parts) == 2 and parts[0] == player_name:
                    return int(parts[1])
    except FileNotFoundError:
        pass
    return 0


def parse_options(raw_input):
    cleaned = raw_input.strip()
    if not cleaned:
        return DEFAULT_OPTIONS
    return [item.strip() for item in cleaned.split(",") if item.strip()]


def determine_outcome(user_choice, computer_choice, options):
    if user_choice == computer_choice:
        return "draw"

    idx = options.index(user_choice)
    rotated = options[idx + 1 :] + options[:idx]
    half = len(rotated) // 2
    beaten_by = rotated[:half]

    if computer_choice in beaten_by:
        return "lose"
    return "win"


def main():
    name = input("Enter your name: ").strip()
    print(f"Hello, {name}")
    score = load_rating(name)

    options_input = input("> ")
    options = parse_options(options_input)
    print("Okay, let's start")

    while True:
        user_choice = input("> ").strip()

        if user_choice == "!exit":
            print("Bye!")
            break
        elif user_choice == "!rating":
            print(f"Your rating: {score}")
            continue
        elif user_choice not in options:
            print("Invalid input")
            continue

        computer_choice = random.choice(options)
        outcome = determine_outcome(user_choice, computer_choice, options)

        if outcome == "draw":
            print(f"There is a draw ({computer_choice})")
            score += 50
        elif outcome == "lose":
            print(f"Sorry, but the computer chose {computer_choice}")
        else:
            print(f"Well done. The computer chose {computer_choice} and failed")
            score += 100


if __name__ == "__main__":
    main()