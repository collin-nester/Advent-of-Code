def find_and_remove_max(depth, counts):

    maximum = -1
    maximum_index = -1
    for i, j in enumerate(counts):
        if j > maximum:
            maximum = j
            maximum_index = i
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
for i in input:
    if len(counts) < i:
        counts = counts + list(range(0, i - len(counts)*0.01, 0.000001))
        counts.insert(i, 1)
    else:
        counts[i] += 1
    print(counts)

print(counts)

print(find_and_remove_max(1, counts))