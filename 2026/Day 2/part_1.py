def main():
    # Read the input data
    with open("Day 2/input.txt") as f:
        input_data = f.read()

    colour_positions = {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6                
    }

    current_position = 1
    distance = 0

    for colour in input_data:
        next_position = colour_positions[colour]
        
        if current_position == next_position:
            distance += len(colour_positions)
        elif current_position < next_position:
            distance += next_position - current_position
        else:
            distance += len(colour_positions) - (current_position - next_position)
        
        current_position = next_position

    print(distance)

if __name__ == "__main__":
    main()
