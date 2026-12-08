import re

def main():
    with open("Day 8/input.txt") as f:
        input_data = f.read()

    seed = re.search("Seed: .+", input_data).group()[6:]
    start = int(re.search("Password start: [0-9]+", input_data).group()[16:])
    length = int(re.search("Password length: [0-9]+", input_data).group()[17:])

    extended_seed = seed
    step = 1

    while len(extended_seed) < start + length:
        extension = extended_seed[step - 1 : 2*step - 1][::-1]
        extended_seed += extension
        step += 1

    password = extended_seed[start - 1 : start + length - 1]
    print(password)

if __name__ == "__main__":    
    main()
