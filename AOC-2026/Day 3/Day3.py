import os
os.chdir(os.path.dirname(__file__))
file = 'input.txt'
with open(file) as f:
    map_rows = f.read().strip().split('\n')

row_dict = dict()
col_dict = dict()
positions = set() # used in part 2
for ir, row in enumerate(map_rows):
    for ic, col in enumerate(row):
        if col == '#':
            if ir not in row_dict:
                row_dict[ir] = set()
            row_dict[ir].add(ic)
            if ic not in col_dict:
                col_dict[ic] = set()
            col_dict[ic].add(ir)
            positions.add((ir, ic))
# Part 1
# For each row, go through the column indices that have trees, then check which other rows that are in the same columns
# store these row indices in other_rows_in_line and the associated column indices in other_rows_in_line_dict, whenever
# new row indices are checked, see if any of them have the same row indices as any of those previously stored in
# other_rows_in_line -if so, they will form rectangles and the new row indices along with the corresponding column indices
# will be the bottom right corners of the new rectangles (since rows are scanned top to bot and left to right). For all
# of these rectangles, check if the differences between the row indices and the column indices are the same, if so they
# form squares.
squares = 0
for ir, cols in row_dict.items():
    if len(cols) > 1:
        other_rows_in_line = set()
        other_rows_in_line_dict = dict()
        for ic in cols:
            other_rows_in_same_col = col_dict[ic]-{ir}
            matching_bottom_right_corners = other_rows_in_same_col.intersection(other_rows_in_line)
            for ir_ in matching_bottom_right_corners:
                if not ir_ in other_rows_in_line_dict:
                    continue
                for ic_ in other_rows_in_line_dict[ir_]:
                    if abs(ic_ - ic) == ir_ - ir:
                        squares += 1
                        break
            other_rows_in_line = other_rows_in_line.union(other_rows_in_same_col)
            for ir_ in other_rows_in_same_col:
                if not ir_ in other_rows_in_line_dict:
                    other_rows_in_line_dict[ir_] = []
                other_rows_in_line_dict[ir_].append(ic)
print("1st:", squares)

# Part 2
# Start from any tree position p1 (r, c) and check the row and column differences (dr, dc) to another tree position p2 (r - dr, c - dc).
# Then check if there is any other tree at a position:
# 1. p3 = (r - dc, c + dr) position, if so check if there's another tree at position p4 = (r - dc - dr, c + dr - dc)
# and if not, then
# 2. p3 = (r + dc, c - dr) position, if so check if there's another tree at position p4 = (r + dc - dr, c - dr - dc)
# with these points, one has:
# p1 - p2 = (dr, dc)
# p3 - p4 = (dr, dc)
# p1 - p3 = (dc, -dr) (for 1.), p1 - p3 = (-dc, dr) (for 2.), 
# p2 - p4 = (dc, -dr) (for 1.), p2 - p4 = (-dc, dr) (for 2.)
# The magnitude of all of these line segments are the same so they have the same length, and since there are two pairs
# with opposite order for the slopes, these pairs are orthogonal => they form a square

squares_2 = 0
square_corners = set()
while positions:
    ref = positions.pop()
    for pos in positions:
        dr = ref[0] - pos[0]
        dc = ref[1] - pos[1]
        pos_1 = (ref[0] - dc, ref[1] + dr)
        if pos_1 in positions:
            pos_2 = (pos_1[0] - dr, pos_1[1] - dc)
            if pos_2 in positions:
                corners = tuple(sorted([ref, pos, pos_1, pos_2], key=lambda x:(x[0], x[1]), reverse=True))
                square_corners.add(corners)
                continue
        pos_1 = (ref[0] + dc, ref[1] - dr)
        if pos_1 in positions:
            pos_2 = (pos_1[0] - dr, pos_1[1] - dc)
            if pos_2 in positions:
                corners = tuple(sorted([ref, pos, pos_1, pos_2], key=lambda x:(x[0], x[1]), reverse=True))
                square_corners.add(corners)
                continue
print("2nd:", len(square_corners))