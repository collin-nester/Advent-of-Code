def find_and_remove_max(depth, counts):

    maximum = -1
    maximum_index = -1
    for i, j in enumerate(counts):
        if j > maximum:
            maximum = j
            maximum_index = i
            print(maximum)
    counts[maximum_index] = 0

    print(maximum_index)

    if depth == 3:
        return maximum_index
    else:
        return find_and_remove_max(depth + 1, counts) * maximum_index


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