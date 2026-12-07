# Read input
with open('input.txt', 'r') as f:
    inputs = f.read()
    inputs = inputs.split('\n')

# P1 - multiply the 3 most common IDs 
from collections import Counter 
from functools import reduce

counts = Counter(inputs)
# [(id, count), ...]
most_common_3 = counts.most_common(3)
# Multiply the 3 numbers
p1_ans = reduce(lambda x, y: x*y, [int(id) for id, count in most_common_3])
print(p1_ans)

# P2 
least_common_3 = counts.most_common()[:-4:-1]
p2_ans = reduce(lambda x, y: x*y, [int(id) for id, count in least_common_3])
print(p2_ans) 