import re

def main():
    # Read the input data
    with open("Day 5/input.txt") as f:
        buttons = f.read().split(" ")

    permutations = generate_permutations(len(buttons))

    reachable_numbers = set(())
    for sequence in permutations:
        number = evaluate_sequence(buttons, sequence)
        reachable_numbers.add(number)

    print(sum(reachable_numbers))

def generate_permutations(number_of_buttons):
    permutations = []

    for i in range(number_of_buttons):
        permutations.append([i])

        for j in range(number_of_buttons):
            permutations.append([i, j])

            for k in range(number_of_buttons):
                permutations.append([i, j, k])

    return permutations

def evaluate_sequence(buttons, sequence):
    number = 0

    for this_button in sequence:
        number = press_button(buttons[this_button], number)

    return number

def press_button(button, number):
    if re.match("\\[[0-9]\\]", button):
        # [A]
        return number * 10 + int(button[1])
    elif re.match("\\[\\*[0-9]\\]", button):
        # [*A]
        return number * int(button[2])
    elif re.match("\\[/[0-9]\\]", button):
        # [/A]
        return number // int(button[2])
    elif re.match("\\[[0-9]->[0-9]\\]", button):
        # [A->B]
        original = button[1]
        new = button[4]
        return int(str(number).replace(original, new))
    elif button == "[oct]":
        # [oct]
        return int(oct(number)[2:])
    elif button == "[bksp]":
        # [bksp]
        return number // 10

if __name__ == "__main__":
    main()
