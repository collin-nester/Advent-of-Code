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
            for square_size in range(1, i_remain * (i_remain < j_remain) + j_remain * (j_remain <= i_remain)):
                left_bound = square_size + j
                bottom_bound = square_size + i
                square_count += (input[bottom_bound][j] == "#") * (input[bottom_bound][left_bound] == "#") * (input[i][left_bound] == "#")
                print("Square count: " + str(square_count) + ", i: " + str(i) + ", j: " + str(j) + ", Square size: " + str(square_size))
print(square_count)