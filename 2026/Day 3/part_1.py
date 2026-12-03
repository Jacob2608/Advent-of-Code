def main():
    # Read the input data
    with open("Day 3/input.txt") as f:
        grid = [list(line) for line in f.read().split()]

    num_squares = 0
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            num_squares += check_squares(grid, x, y)

    print(num_squares)

def check_squares(grid, start_x, start_y):
    if grid[start_y][start_x] != "#":
        return 0

    sweep_start = start_x + 1
    sweep_stop = min(sweep_start + len(grid) - (start_y + 1), len(grid))

    num_squares = 0
    for current_x in range(sweep_start, sweep_stop):
        if grid[start_y][current_x] == "#":
            side_length = current_x - start_x

            if (grid[start_y + side_length][start_x] == "#"
                and grid[start_y + side_length][start_x + side_length] == "#"):

                num_squares += 1

    return num_squares

if __name__ == "__main__":
    main()
