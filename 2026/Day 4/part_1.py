import math

def main():
    # Read the input data
    with open("Day 4/input.txt") as f:
        barcodes = f.read().split()

    total_instructions = 0
    for barcode in barcodes:
        total_instructions += len(minimum_instruction(barcode))

    print(total_instructions)

def minimum_instruction(barcode):
    for i in range(len(barcode)):
        this_instruction = list(barcode[:i + 1])

        if check_instruction(barcode, this_instruction):
            return this_instruction

def check_instruction(barcode, instruction):
    total_substrings = math.ceil(len(barcode) / len(instruction))

    for substring_number in range(total_substrings):
        substring_start_index = substring_number * len(instruction)
        substring_stop_index = (substring_number + 1) * len(instruction)

        if substring_number == total_substrings - 1:
            this_substring = barcode[substring_start_index :]
        else:
            this_substring = barcode[substring_start_index : substring_stop_index]

        for substring_index in range(len(this_substring)):
            substring_value = this_substring[substring_index]
            instruction_value = instruction[substring_index]

            if substring_value != "?":
                if instruction_value == "?":
                    instruction[substring_index] = substring_value
                elif substring_value != instruction_value:
                    return False

    return True
                
if __name__ == "__main__":
    main()
