import re
import sys

def main():
    sys.setrecursionlimit(10**4) # default is 10**3

    # Read the input data
    with open("Day 5/input.txt") as f:
        buttons = f.read().split(" ")

    found_numbers = set(())

    found_numbers = recursive_logic(0, buttons, found_numbers)

    print(str(len(found_numbers)) + " / 10000 possible to find")
    print("Sum of findable numbers: " + str(sum(found_numbers)))

def recursive_logic(number, buttons, found_numbers):
    found_numbers.add(number)

    available_buttons = find_available_buttons(buttons, number, found_numbers)

    for button in available_buttons:
        new_number = press_button(button, number)
        found_numbers.union(recursive_logic(new_number, buttons, found_numbers))

    return found_numbers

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

def find_available_buttons(buttons, number, found_numbers):
    available_buttons = []

    for button in buttons:
        number_after_press = press_button(button, number)

        if (number_after_press != number
            and number_after_press not in found_numbers
            and number_after_press < 10000):
            
            available_buttons.append(button)

    return available_buttons 

if __name__ == "__main__":
    main()
