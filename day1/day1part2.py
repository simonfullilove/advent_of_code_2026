from collections import Counter

c = Counter(open('input.txt').read().split('\n'))
cl = [int(x[0]) for x in list(c.most_common())[len(c)-4:len(c)-1]]
print(cl[0] * cl[1] * cl[2])