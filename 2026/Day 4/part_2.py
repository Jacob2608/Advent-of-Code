import math

def main():
    # Read the input data
    with open("Day 4/input.txt") as f:
        barcode = list(f.read())

    while "\n" in barcode:
        barcode.remove("\n")
        
    print(len(minimum_instruction(barcode)))
    
def minimum_instruction(barcode):
    for i in range(len(barcode)):
        this_instruction = barcode[:i + 1]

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
