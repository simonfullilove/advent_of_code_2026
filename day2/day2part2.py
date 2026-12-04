from collections import Counter

def get_distance_travelled(current_pos, target_pos):
    if current_pos == target_pos:
        return 6
    s = 'roygbvroygbv'
    start = s.index(current_pos)
    end = s[start:].index(target_pos)
    return end

l = [c for c in open('input.txt').read()][:-1]
counter = Counter(l)
sl = ''
for c in 'rvbgyo':
    try:
        sl += str(c * counter.get(c))
    except:
        pass

res = 0
current = 'r'
for i in sl:
    res += get_distance_travelled(current, i)
    current = i

print(res)