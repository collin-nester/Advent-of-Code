with open("day_2/input.txt", "r") as reader:
    instructions = reader.readline()

base_string = "roygbv"
location = 0
previous_instruction_base_string_index = 0

for i in range(len(instructions)):
    current_instruction = instructions[i]
    current_instruction_base_string_index = -1

    for base_string_index in range(len(base_string)):
        if base_string[base_string_index] == current_instruction:
            current_instruction_base_string_index = base_string_index

    distance_traveled = (current_instruction_base_string_index - previous_instruction_base_string_index - 1) % 6 + 1
    location += distance_traveled
    previous_instruction_base_string_index = current_instruction_base_string_index
    print(location)

print(len(instructions)*6-5)