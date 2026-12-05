rows = open('input').read().split()
total_width = len(rows[0])
res = 0

for cur_row_index in range(total_width):
    for cur_col_index in range(total_width):
        if rows[cur_row_index][cur_col_index] != '#':
            continue
        max_sqr_side = total_width - cur_col_index - 1
        if max_sqr_side == 0:
            continue
        for i in range(max_sqr_side):
            try:
                if rows[cur_row_index][cur_col_index + i + 1] == '#' and rows[cur_row_index + i + 1][cur_col_index] == '#' and rows[cur_row_index + i + 1][cur_col_index + i + 1] == '#':
                    res += 1
            except:
                continue
print(res)