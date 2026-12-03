def main():
    # Read the input data
    with open("Day 3/input.txt") as f:
        grid = [list(line) for line in f.read().split()]

    num_squares = 0
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            num_squares += check_squares(grid, x, y)

    print(num_squares)

def check_squares(grid, x_1, y_1):
    # Ensure this cell is a hash
    if grid[y_1][x_1] != "#":
        return 0

    # Iterate through each cell to the right and diagonally below this one (not those directly below)
    num_squares = 0

    for x_2 in range(x_1 + 1, len(grid[0])):
        for y_2 in range(y_1, len(grid)):

            if grid[y_2][x_2] == "#":

                # Find the third and fourth points
                x_side_length = x_2 - x_1
                y_side_length = y_2 - y_1

                x_3 = x_2 - y_side_length
                y_3 = y_2 + x_side_length

                x_4 = x_3 - x_side_length
                y_4 = y_3 - y_side_length

                # Ensure the third and fourth points are in the grid
                if min(x_3, y_3, x_4, y_4) < 0:
                    # Not in grid due to at least one being negative
                    continue

                try:
                    grid[y_3][x_3]
                    grid[y_4][x_4]
                except:
                    # Not in grid due to exceeding grid bounds
                    continue

                # In grid
                if grid[y_3][x_3] == "#" and grid[y_4][x_4] == "#":
                    num_squares += 1

    return num_squares

if __name__ == "__main__":
    main()
