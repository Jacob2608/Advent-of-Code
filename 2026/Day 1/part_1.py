def main():
    # Read the input data
    with open("Day 1/input.txt") as f:
        input_data = f.read().split("\n")

    # Store the input numbers and the amount of times they occur in a dictionary 
    number_occurences = dict(())

    for num in input_data:
        if num in number_occurences.keys():
            number_occurences[num] += 1
        else:
            number_occurences[num] = 1

    # Find the amount of times the 3 most common numbers occur
    highest_occurences = sorted(number_occurences.values(), reverse=True)[:3]

    # Find the product of these numbers
    product = 1
    for num in number_occurences:
        if number_occurences[num] in highest_occurences:
            product *= int(num)

    print(product)

if __name__ == "__main__":
    main()

# Answer: 126865256
