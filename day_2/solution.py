# Read input
with open('input.txt', 'r') as f:
    inputs = f.read()
    chars = [char for char in inputs]

# P1 

# r o y g b v
ordering = {
    'r': 1,
    'o': 2,
    'y': 3,
    'g': 4,
    'b': 5,
    'v': 6
}

# Distance between two colors is the diff between their ordering, with wrapping as 
# you can only head forward. 
def calc_dist(prev, curr):
    d = (ordering[curr] - ordering[prev]) % len(ordering)
    return d or len(ordering)  # same colour = full lap


prev = 'r'
p1_ans = 0 
for cur in chars:
    p1_ans += calc_dist(prev, cur)
    prev = cur 

print(p1_ans)

# P2 

# Re-arrange in order to get it to move the furthest distance possible. 
# For each color, always try and find the same color (longest distance). 
# If that does not exist, move backwards until you find one. 

# can use a bidict but I'm lazy 
rev_ordering = {
    1: 'r',
    2: 'o',
    3: 'y',
    4: 'g',
    5: 'b',
    6: 'v'
}

from collections import Counter

prev = 'r'
count = Counter(chars)
total = len(chars) 
p2_ans = 0

while total != 0:
    # best = same char 
    best = prev

    # Same char does not exist
    while count[best] == 0: 
        # Find next best char 
        best_ind = ordering[best] - 1
        if best_ind == 0: 
            best_ind = 6 

        best = rev_ordering[best_ind]

    p2_ans += calc_dist(prev, best)
    prev = best 
    count[best] -= 1
    total -= 1

print(p2_ans)

    

    








