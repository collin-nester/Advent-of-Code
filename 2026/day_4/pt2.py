with open("day_4/input.txt", "r") as reader:
    input = reader.readlines()

input_string = ""
for i, j in enumerate(input):
    input_string += j.strip()

def instruction_count(barcode):
    for i in range(1, len(barcode)):
        segment = barcode[0:i]
        is_valid = True
        for index in range(1, len(barcode)):
            segment_index = index % len(segment)
            if segment[segment_index] == "?":
                segment = segment[:segment_index] + barcode[index] + segment[segment_index + 1:]
            elif barcode[index] != segment[segment_index] and barcode[index] != "?":
                is_valid = False
        if is_valid:
            print(segment)
            return i
    return len(barcode)
                
num_instructions = instruction_count(input_string)

print(num_instructions)