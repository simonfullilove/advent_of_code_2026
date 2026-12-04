def get_distance_travelled(current_pos, target_pos):
    if current_pos == target_pos:
        return 6
    s = 'roygbvroygbv'
    start = s.index(current_pos)
    end = s[start:].index(target_pos)
    return end

l = [c for c in open('input.txt').read()][:-1]

res = 0
current = 'r'
for i in l:
    res += get_distance_travelled(current, i)
    current = i

print(res)