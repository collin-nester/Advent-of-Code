with open("day_3/input.txt", "r") as reader:
    input = reader.readlines()

for i, j in enumerate(input):
    input[i] = j.strip()

square_count = 0
for i in range(0, len(input)-1):
    for j in range(0, len(input[0])-1):

        if input[i][j] == "#":
            i_remain = len(input) - i
            j_remain = len(input[0]) - j
            for rows_down in range(0, 1 + j * (j < (i_remain - 2)) + (i_remain - 2) * (j >= (i_remain - 2))):
                for square_size in range(1, (i_remain - rows_down) * ((i_remain - rows_down) < j_remain) + j_remain * ((i_remain - rows_down) >= j_remain)):
                    right_coords = [i + rows_down, j + square_size]
                    down_coords = [right_coords[0] + square_size, right_coords[1] - rows_down]
                    left_coords = [down_coords[0] - rows_down, down_coords[1] - square_size]
                    square_count += (input[right_coords[0]][right_coords[1]] == "#") * (input[down_coords[0]][down_coords[1]] == "#") * (input[left_coords[0]][left_coords[1]] == "#")
print(square_count)