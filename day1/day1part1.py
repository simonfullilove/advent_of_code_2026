from collections import Counter

c = Counter(open('input.txt').read().split('\n'))
cl = [int(x[0]) for x in c.most_common(3)]
print(cl[0] * cl[1] * cl[2])