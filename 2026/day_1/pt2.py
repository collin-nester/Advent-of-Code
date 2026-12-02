def find_and_remove_max(depth, counts):

    minimum = 1000
    minimum_index = -1
    for i, j in enumerate(counts):
        if j < minimum and j != 0:
            minimum = j
            minimum_index = i
            print(minimum)
    counts[minimum_index] = 0

    print(minimum_index)

    if depth == 3:
        return minimum_index
    else:
        return find_and_remove_max(depth + 1, counts) * minimum_index


with open("input.txt", "r") as reader:
    input = reader.readlines()

for i, j in enumerate(input):
    input[i] = int(j.strip())

    
counts = []
for id in input:
    if len(counts) <= id:
        additional_length = list(range(id - len(counts) + 1))
        for i in range(id - len(counts) + 1):
            additional_length[i] = 0
        counts = counts + additional_length
        counts.insert(id, 1)
    else:
        counts[id] += 1

print(counts)

print(find_and_remove_max(1, counts))