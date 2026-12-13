def find_shortest_repeating_pattern(s):
    for i in range(len(s)):
        pattern, pattern_filled = s[0:i+1], s[0:i+1]
        while len(pattern_filled) < len(s):
            pattern_filled += pattern
        if s == pattern_filled[:len(s)]:
            return [len(pattern), pattern]

def replace_markers(inputstring, avail_chars):
    output_strings = []
    if '?' not in inputstring:
        output_strings.append(inputstring)
        return output_strings
    i = inputstring.index('?')

    transformed_strs = []

    for char in avail_chars:
        new_string = inputstring[:i] + char + inputstring[i+1:]
        transformed_strs.append(new_string)

    if '?' in new_string:
        for s in transformed_strs:
            output_strings.extend(replace_markers(s, avail_chars))
    else:
        output_strings.extend(transformed_strs)

    return output_strings

res = 0
inputs = open('input').read().split()
for s in inputs:
    avail_chars = [c for c in s if c != '?']
    if len(avail_chars) == 0:
        avail_chars = ['r']
    marker_idxs = [c for c in range(len(s)) if s[c] == '?']

    perms = replace_markers(s, avail_chars)

    best_score = len(s)
    winning_pattern = ""

    for perm in perms:
        new_res = find_shortest_repeating_pattern(perm)
        score = new_res[0]
        if score < best_score:
            best_score = score
            winning_pattern = new_res[1]
    res += best_score

print(res)