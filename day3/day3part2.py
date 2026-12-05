def is_square(left_corner_row, left_corner_col, right_corner_row_offset, right_corner_col_offset):
    # find bottom left and right indices based on top left and right indices
    top_right_corner = [left_corner_row + right_corner_row_offset, left_corner_col + right_corner_col_offset]
    bottom_right_corner = [top_right_corner[0] + right_corner_col_offset, top_right_corner[1] - right_corner_row_offset]
    bottom_left_corner = [bottom_right_corner[0] - right_corner_row_offset, bottom_right_corner[1] - right_corner_col_offset]

    # abort if negative indices present
    if any(a < 0 for a in bottom_left_corner + bottom_left_corner):
        return

    # check if bottom corners are valid indices
    try:
        if rows[bottom_right_corner[0]][bottom_right_corner[1]] == '#' and rows[bottom_left_corner[0]][bottom_left_corner[1]] == '#':
            return True
    except IndexError:
        return

rows = open('input').read().split()
total_width = len(rows)
res = 0

for cur_row_idx in range(total_width):
    for cur_col_idx in range(total_width):
        # skip non-corner cells
        if rows[cur_row_idx][cur_col_idx] != '#':
            continue

        # when a top left corner is found, search for valid top right corners
        poss_right_corners = []
        for row in rows[cur_row_idx:]:
            poss_right_corners.append(row[cur_col_idx + 1:])
        for r_corner_row_idx in range(len(poss_right_corners)):
            for r_corner_col_idx in range(len(poss_right_corners[r_corner_row_idx])):
                # when valid top right corner found, check if other indices form a valid square
                if poss_right_corners[r_corner_row_idx][r_corner_col_idx] == '#':
                    if is_square(cur_row_idx, cur_col_idx, r_corner_row_idx, r_corner_col_idx + 1):
                        res += 1

print(res)