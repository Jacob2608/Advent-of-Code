def main():
    # Read the input data
    with open("Day 2/input.txt") as f:
        input_data = f.read()

    colour_positions = {
        "r": 6,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5                
    }

    colour_positions_reverse = {
        6: "r",
        1: "o",
        2: "y",
        3: "g",
        4: "b",
        5: "v"             
    }

    sorted_program = sort_program(input_data, colour_positions, colour_positions_reverse)

    print(count_distance(sorted_program, colour_positions))

def sort_program(program, colour_positions, colour_positions_reverse):
    program_numeric = [colour_positions[colour] for colour in program]

    program_numeric.sort(reverse = True)

    return [colour_positions_reverse[position] for position in program_numeric]

def count_distance(program, colour_positions):
    current_position = 6
    distance = 0

    for colour in program:
        next_position = colour_positions[colour]
        
        if current_position == next_position:
            distance += len(colour_positions)
        elif current_position < next_position:
            distance += next_position - current_position
        else:
            distance += len(colour_positions) - (current_position - next_position)
        
        current_position = next_position

    return distance

if __name__ == "__main__":
    main()
