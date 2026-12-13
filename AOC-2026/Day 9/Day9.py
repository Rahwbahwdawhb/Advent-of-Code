import os
os.chdir(os.path.dirname(__file__))
file = 'input.txt'
# file = 'ex.txt'
with open(file) as f:
    data_list = f.read().strip().split('\n')



trace_time_dict = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J':13}
"""
| takes 2 microseconds to print.
- takes 3 microseconds to print.
F takes 5 microseconds to print.
7 takes 7 microseconds to print.
L takes 11 microseconds to print.
J takes 13 microseconds to print. 
"""
class Trace:
    def __init__(self, row, col, ch):
        self.row = row
        self.col = col
        self.print_time = trace_time_dict[ch] * (1 + row + 1000 * col)
        connections = []

trace_dict = dict()
obstructions = set()
damaged_traces = set()
rows = []
for ir, row in enumerate(data_list):
    temp = []
    for ic, ch in enumerate(row):
        temp.append(ch)
        if ch == '.':
            damaged_traces.add((ir, ic))
            continue
        if ch == '#':
            obstructions.add((ir, ic))
            continue
        print_time = trace_time_dict[ch] * (1 + ir + 1000 * ic)
        trace_dict[(ir, ic)] = [ch, print_time]
    rows.append(temp)

corners = [((0, 0), 'F'), ((0, ic), '7'), ((ir, 0), 'L'), ((ir, ic), 'J')]
for position, ch in corners:
    if not position in trace_dict and position not in obstructions:
        print_time = trace_time_dict[ch] * (1 + position[0] + 1000 * position[1])
        trace_dict[position] = [ch, print_time]

def print_circuit(trace_dict, ir_max,  ic_max):
    circuit_list = []
    for ir in range(0, ir_max + 1):
        row = []
        for ic in range(0, ic_max + 1):
            if (ir, ic) in obstructions:
                ch = '#'
            elif (ir, ic) in trace_dict:
                ch = trace_dict[(ir, ic)][0]
            else:
                ch = '.'
            row.append(ch)
        circuit_list.append(''.join(row) + '\n')
    print(''.join(circuit_list))

ir_max = ir
ic_max = ic
for obstruction in obstructions:
    if obstruction[0] == 0:
        ic = obstruction[1] + 1
        position = (0, ic)
        if position not in obstructions and position not in trace_dict and ic < ic_max:
            print_time = trace_time_dict['F'] * (1 + 1000 * ic)
            trace_dict[position] = ['F', print_time]
        ic = obstruction[1] - 1
        position = (0, ic)
        if position not in obstructions and position not in trace_dict and ic > 0:
            print_time = trace_time_dict['7'] * (1 + 1000 * ic)
            trace_dict[position] = ['7', print_time]
    if obstruction[0] == ir_max:
        ic = obstruction[1] + 1
        position = (ir_max, ic)
        if position not in obstructions and position not in trace_dict and ic < ic_max:
            print_time = trace_time_dict['L'] * (1 + ir_max + 1000 * ic)
            trace_dict[position] = ['L', print_time]
        ic = obstruction[1] - 1
        position = (ir_max, ic)
        if position not in obstructions and position not in trace_dict and ic > 0:
            print_time = trace_time_dict['J'] * (1 + ir_max + 1000 * ic)
            trace_dict[position] = ['J', print_time]
    if obstruction[1] == ic_max:
        ir = obstruction[0] + 1
        position = (ir, ic_max)
        if position not in obstructions and position not in trace_dict and ir < ir_max:
            print_time = trace_time_dict['7'] * (1 + ir + 1000 * ic_max)
            trace_dict[position] = ['7', print_time]
        ir = obstruction[0] - 1
        position = (ir, ic_max)
        if position not in obstructions and position not in trace_dict and ir > 0:
            print_time = trace_time_dict['J'] * (1 + ir + 1000 * ic_max)
            trace_dict[position] = ['J', print_time]
    if obstruction[1] == 0:
        ir = obstruction[0] + 1
        position = (ir, 0)
        if position not in obstructions and position not in trace_dict and ir < ir_max:
            print_time = trace_time_dict['F'] * (1 + ir)
            trace_dict[position] = ['F', print_time]
        ir = obstruction[0] - 1
        position = (ir, 0)
        if position not in obstructions and position not in trace_dict and ir > 0:
            print_time = trace_time_dict['L'] * (1 + ir)
            trace_dict[position] = ['L', print_time]

#utgår från trace
connection_dict = {'F': [[(0, 1), {'-', 'J', '7'}], [(1, 0), {'|', 'J', 'L'}]],
                   '7': [[(0, -1), {'-', 'F', 'L'}], [(1, 0), {'|', 'J', 'L'}]],
                   'L': [[(0, 1), {'-', 'J', '7'}], [(-1, 0), {'|', '7', 'F'}]],
                   'J': [[(0, -1), {'-', 'F', 'L'}], [(-1, 0), {'|', '7', 'F'}]],
                   '|': [[(1, 0), {'|', 'J', 'L'}], [(-1, 0), {'|', '7', 'F'}]],
                   '-': [[(0, 1), {'-', 'J', '7'}], [(0, -1), {'-', 'L', 'F'}]]}

# last element in each list is what a damaged trace will be tried to be replaced with, the lists
# in the 1st and 2nd elements are contain info about which traces that the damaged trace can be
# connected with and in which directions they would be placed relative to the damaged trace
connection_list = [
[[(0, 1), {'-', '7', 'J'}], [(0, -1), {'-', 'F', 'L'}], '-'],
[[(1, 0), {'|', 'J', 'L'}], [(-1, 0), {'|', '7', 'F'}], '|'],
[[(0, 1), {'-', 'J', '7'}], [(-1, 0), {'|', '7', 'F'}], 'L'],
[[(0, -1), {'-', 'F', 'L'}], [(1, 0), {'|', 'J', 'L'}], '7'],
[[(0, -1), {'-', 'F', 'L'}], [(-1, 0), {'|', '7', 'F'}], 'J'],
[[(0, 1), {'-', 'J', '7'}], [(1, 0), {'|', 'J', 'L'}], 'F']
]
# similar as above, but with info about which neighboring traces (+obstructions)
# that a trace would be blocked by
blocking_list = [
[[(1, 0), {'7', 'F', '#', '-'}], [(0, -1), {'#', 'J', '7', '|'}], 'L'],
[[(-1, 0), {'L', 'J', '#', '-'}], [(0, -1), {'#', 'J', '7', '|'}], 'F'],
[[(1, 0), {'F', '7', '#', '-'}], [(0, 1), {'#', 'F', 'L', '|'}], 'J'],
[[(-1, 0), {'L', 'J', '#', '-'}], [(0, 1), {'#', 'F', 'L', '|'}], '7'],
[[(-1, 0), {'L', 'J', '#', '-'}], [(1, 0), {'#', 'F', '7', '-'}], '-'],
[[(0, -1), {'7', 'J', '#', '|'}], [(0, 1), {'#', 'F', 'L', '|'}], '|'],
]
#kanter behandlas separat, bara 2 krav, spara rader så kan index-kolla för matches direkt

"""
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
"""
# p_stop = None
# fixed_traces = set()
# while True:
#     damaged_traces -= fixed_traces
#     fixed_traces = set()
#     for ir, ic in damaged_traces:
#         position = (ir, ic)
#         if position in trace_dict or position in obstructions:
#             continue
#         matched = False
#         for possible_connections_1, possible_connections_2, trace in connection_list:
#             position_1 = (possible_connections_1[0][0] + ir, possible_connections_1[0][1] + ic)
#             # Check for valid position and that 
#             if position_1 not in trace_dict or trace_dict[position_1][0] not in possible_connections_1[1]:
#                 continue
#             position_2 = (possible_connections_2[0][0] + ir, possible_connections_2[0][1] + ic)
#             if position_2 not in trace_dict or trace_dict[position_2][0] not in possible_connections_2[1]:
#                 continue
#             print_time = trace_time_dict[trace] * (1 + ir + 1000 * ic)
#             position = (ir, ic)
#             trace_dict[position] = [trace, print_time]
#             fixed_traces.add(position)
#             matched = True
#             rows[ir][ic] = trace
#             break
#         if (ir, ic) == p_stop:
#             1
#         if not matched:
#             for possible_blocks_1, possible_blocks_2, trace in blocking_list:
#                 # print(trace)
#                 ir_ = possible_blocks_1[0][0] + ir
#                 ic_ = possible_blocks_1[0][1] + ic
#                 if (ir_ >= 0 and ir_ <= ir_max) and (ic_ >= 0 and ic_ <= ic_max) and rows[ir_][ic_] not in possible_blocks_1[1]:
#                     continue
#                 # if (ir_ >= 0 and ir_ <= ir_max) and (ic_ >= 0 and ic_ <= ic_max):
#                 #     position = (ir_, ic_)
#                 #     if (position in trace_dict and trace_dict[position][0] not in possible_blocks_1[1]) or position not in obstructions:
#                 #         continue
#                 ir_ = possible_blocks_2[0][0] + ir
#                 ic_ = possible_blocks_2[0][1] + ic
#                 if (ir_ >= 0 and ir_ <= ir_max) and (ic_ >= 0 and ic_ <= ic_max) and rows[ir_][ic_] not in possible_blocks_2[1]:
#                     continue
#                 # if (ir_ >= 0 and ir_ <= ir_max) and (ic_ >= 0 and ic_ <= ic_max):
#                 #     position = (ir_, ic_)
#                 #     if (position in trace_dict and trace_dict[position][0] not in possible_blocks_2[1]) or position not in obstructions:
#                 #         continue
#                 print_time = trace_time_dict[trace] * (1 + ir + 1000 * ic)
#                 position = (ir, ic)
#                 trace_dict[position] = [trace, print_time]
#                 fixed_traces.add(position)
#                 rows[ir][ic] = trace
#                 break
#     # print_circuit(trace_dict, ir_max,  ic_max)
#     # 1
#     if not fixed_traces:
#         break

# # part 1 answer
# total_print_time = 0
# for position, trace_info in trace_dict.items():
#     total_print_time += trace_info[-1]
# print(total_print_time)
# verkar ej ta bort tillräckligt m fixed traces, ska vara 15 kvar

# part 1
def search_1(ir, ic):
    matched = False
    position = None
    trace = None
    print_time = None
    for possible_connections_1, possible_connections_2, trace in connection_list:
        position_1 = (possible_connections_1[0][0] + ir, possible_connections_1[0][1] + ic)
        if position_1 not in trace_dict or trace_dict[position_1][0] not in possible_connections_1[1]:
            continue
        position_2 = (possible_connections_2[0][0] + ir, possible_connections_2[0][1] + ic)
        if position_2 not in trace_dict or trace_dict[position_2][0] not in possible_connections_2[1]:
            continue
        print_time = trace_time_dict[trace] * (1 + ir + 1000 * ic)
        position = (ir, ic)
        matched = True
        break
    if not matched:
        for possible_blocks_1, possible_blocks_2, trace in blocking_list:
            ir_ = possible_blocks_1[0][0] + ir
            ic_ = possible_blocks_1[0][1] + ic
            if (ir_ >= 0 and ir_ <= ir_max) and (ic_ >= 0 and ic_ <= ic_max) and rows[ir_][ic_] not in possible_blocks_1[1]:
                continue
            ir_ = possible_blocks_2[0][0] + ir
            ic_ = possible_blocks_2[0][1] + ic
            if (ir_ >= 0 and ir_ <= ir_max) and (ic_ >= 0 and ic_ <= ic_max) and rows[ir_][ic_] not in possible_blocks_2[1]:
                continue
            print_time = trace_time_dict[trace] * (1 + ir + 1000 * ic)
            position = (ir, ic)
            break
    return position, trace, print_time

fixed_traces = set()
while True:
    damaged_traces -= fixed_traces
    fixed_traces = set()
    for ir, ic in damaged_traces:
        position = (ir, ic)
        position, trace, print_time = search_1(ir, ic)
        if position:
            trace_dict[position] = [trace, print_time]
            fixed_traces.add(position)
            rows[ir][ic] = trace
    if not fixed_traces:
        break
total_print_time = 0
for position, trace_info in trace_dict.items():
    total_print_time += trace_info[-1]
print(total_print_time == 7949369805) #for input
# print(total_print_time == 1853455) #for last example
1


# part 2
in_dict_1 = set()
in_dict_2 = set()
in_dict_3 = set()
in_dict_4 = set()
in_dict_5 = set()
in_dict_6 = set()
def search_2(ir, ic):
    matched = False
    position = None
    trace = None
    print_time = None
    for possible_connections_1, possible_connections_2, trace in connection_list:
        position_1 = (possible_connections_1[0][0] + ir, possible_connections_1[0][1] + ic)
        position_2 = (possible_connections_2[0][0] + ir, possible_connections_2[0][1] + ic)
        if position_1[0] < 0 or position_1[0] > ir_max or position_2[0] < 0 or position_2[0] > ir_max:
            continue
        if position_1[1] < 0 or position_1[1] > ic_max or position_2[1] < 0 or position_2[1] > ic_max:
            continue
        if position_1 in obstructions:
            in_dict_1.add(position_1)
            continue
        if position_2 in obstructions:
            in_dict_1.add(position_2)
            continue
        if position_1 in trace_dict and position_2 in trace_dict:
            # in_dict.add(position_1)
            # in_dict.add(position_2)
            continue
            possible_traces_from_position_1 = connection_dict[trace_dict[position_1][0]]
            possible_traces_from_position_2 = connection_dict[trace_dict[position_2][0]]
            matching_set = set()
            for dir_1, possbile_traces_1 in possible_traces_from_position_1:
                if position_1[0] + dir_1[0] != ir or position_1[1] + dir_1[1] != ic:
                    continue
                for dir_2, possbile_traces_2 in possible_traces_from_position_2:
                    if position_2[0] + dir_2[0] != ir or position_2[1] + dir_2[1] != ic:
                        continue
                    matching_set = possbile_traces_1.intersection(possbile_traces_2)
                    if len(matching_set) > 1:
                        print(matching_set)
                        1
                    break
            if matching_set:
                print("shouldn't be here?")
                1
            # at least one is blocking if here,
            continue
        if position_1 in damaged_traces and position_2 in damaged_traces:
            in_dict_2.add(position_1)
            in_dict_2.add(position_2)
            continue
        if position_1 not in damaged_traces and position_2 not in trace_dict:
            if position_2 in damaged_traces and position_1 in trace_dict:
                possible_connections_1, possible_connections_2 = possible_connections_2, possible_connections_1
                position_1, position_2 = position_2, position_1
            else:
                in_dict_3.add(position_1)
                in_dict_3.add(position_2)
                continue
        # position_1 in damaged_traces and position_2 in trace_dict
        # check that the damage point under test (ir, ic) can be reached from the known trace position_2
        can_reach_ir_ic = False
        for possible_connections_from_position_2 in connection_dict[trace_dict[position_2][0]]:
            if position_2[0] + possible_connections_from_position_2[0][0] == ir and position_2[1] + possible_connections_from_position_2[0][1] == ic:
                can_reach_ir_ic = True
                break
        if not can_reach_ir_ic:
            continue
        # position_1 in damaged_traces, position_2 in trace_dict, trace
        can_check_other_point = False
        for possible_traces_at_position_1 in connection_dict[trace]:
            if possible_traces_at_position_1[0] != possible_connections_2[0]:
                can_check_other_point = True
                direction_from_position_1 = possible_traces_at_position_1[0]
                possible_traces_at_position_1 = possible_traces_at_position_1[1]
                break
        if not can_check_other_point:
            print("weird")
            1
        # position that position_1 has to be connected to
        position_to_check = (position_1[0] + direction_from_position_1[0], position_1[1] + direction_from_position_1[1])
        if position_to_check not in trace_dict: # is the trace on the other side of the connection of position_1 known
            in_dict_4.add(position_1)
            in_dict_4.add(position_2)
            continue
        can_reach_position_1 = False
        for dir, possible_connecting_traces in connection_dict[trace_dict[position_to_check][0]]:
            if (position_to_check[0] + dir[0], position_to_check[1] + dir[1]) == position_1:
                matching_set = possible_connecting_traces.intersection(possible_traces_at_position_1)
                if len(matching_set) > 1:
                    print("wtf")
                    1
                can_reach_position_1 = True
                break
        if not can_reach_position_1:
            in_dict_5.add(position_1)
            in_dict_5.add(position_2)
            print(f"p1={position_1}, p2={position_2}, x={(ir, ic)}, ?={position_to_check}")
            print(f"p2={trace_dict[position_2][0]}, ?={trace_dict[position_to_check][0]}, x={trace}")
            print()
            for p in [position_1, position_2]:
                for dr, dc in [(0,1),[0,-1],(1,0),(-1,0)]:
                    p_test = (p[0]+dr,p[1]+dc)
                    if p_test in obstructions or p_test[0] < 0 or p_test[0] > ir_max or p_test[1] < 0 or p_test[1] > ic_max:
                        in_dict_6.add(p)
                        1
            if direction_from_position_1 == (1, 0) and (trace_dict[position_to_check][0] in {'7', '-', 'F'} or position_to_check in obstructions):
                p1_to_check = (position_1[0], position_1[1] + 1)
                p2_to_check = (position_1[0], position_1[1] - 1)
                # if (p1_to_check in trace_dict and trace_dict[p1_to_check][0] in {'-', 'J', '7'}):
                #     return (ir, ic), trace, position_1, 'L'
                if (p1_to_check in trace_dict and trace_dict[p1_to_check][0] in {'|', 'F', 'L'}) or p1_to_check in obstructions:
                    return (ir, ic), trace, position_1, 'J'
                # elif (p2_to_check in trace_dict and trace_dict[p2_to_check][0] in {'-', 'L', 'F'}):
                #     return (ir, ic), trace, position_1, 'J'
                elif (p2_to_check in trace_dict and trace_dict[p2_to_check][0] in {'|', 'J', '7'}) or p2_to_check in obstructions:
                    return (ir, ic), trace, position_1, 'L'
            if direction_from_position_1 == (-1, 0) and (trace_dict[position_to_check][0] in {'L', '-', 'J'} or position_to_check in obstructions):
                p1_to_check = (position_1[0], position_1[1] + 1)
                p2_to_check = (position_1[0], position_1[1] - 1)
                # if (p1_to_check in trace_dict and trace_dict[p1_to_check][0] in {'-', 'J', '7'}):
                #     return (ir, ic), trace, position_1, 'F'
                if (p1_to_check in trace_dict and trace_dict[p1_to_check][0] in {'|', 'F', 'L'}) or p1_to_check in obstructions:
                    return (ir, ic), trace, position_1, '7'
                # elif (p2_to_check in trace_dict and trace_dict[p2_to_check][0] in {'-', 'L', 'F'}):
                #     return (ir, ic), trace, position_1, '7'
                elif (p2_to_check in trace_dict and trace_dict[p2_to_check][0] in {'|', 'J', '7'}) or p2_to_check in obstructions:
                    return (ir, ic), trace, position_1, 'F'
            if direction_from_position_1 == (0, 1) and (trace_dict[position_to_check][0] in {'L', '|', 'F'} or position_to_check in obstructions):
                p1_to_check = (position_1[0] + 1, position_1[1])
                p2_to_check = (position_1[0] - 1, position_1[1])
                # if (p1_to_check in trace_dict and trace_dict[p1_to_check][0] in {'J', '|', 'L'}):
                #     return (ir, ic), trace, position_1, '7'
                if (p1_to_check in trace_dict and trace_dict[p1_to_check][0] in {'7', '-', 'F'}) or p1_to_check in obstructions:
                    return (ir, ic), trace, position_1, 'J'
                # elif (p2_to_check in trace_dict and trace_dict[p2_to_check][0] in {'7', '|', 'F'}):
                #     return (ir, ic), trace, position_1, 'J'
                elif (p2_to_check in trace_dict and trace_dict[p2_to_check][0] in {'L', '-', 'J'}) or p2_to_check in obstructions:
                    return (ir, ic), trace, position_1, '7'
            if direction_from_position_1 == (0, -1) and (trace_dict[position_to_check][0] in {'7', '|', 'J'} or position_to_check in obstructions):
                p1_to_check = (position_1[0] + 1, position_1[1])
                p2_to_check = (position_1[0] - 1, position_1[1])
                # if (p1_to_check in trace_dict and trace_dict[p1_to_check][0] in {'J', '|', 'L'}):
                #     return (ir, ic), trace, position_1, 'F'
                if (p1_to_check in trace_dict and trace_dict[p1_to_check][0] in {'7', '-', 'F'}) or p1_to_check in obstructions:
                    return (ir, ic), trace, position_1, 'L'
                # elif (p2_to_check in trace_dict and trace_dict[p2_to_check][0] in {'7', '|', 'F'}):
                #     return (ir, ic), trace, position_1, 'L'
                elif (p2_to_check in trace_dict and trace_dict[p2_to_check][0] in {'L', '-', 'J'}) or p2_to_check in obstructions:
                    return (ir, ic), trace, position_1, 'F'
            continue

            # values = traces that can be placed between traces in keys if 2nd trace in key is blocking direction connection by a trace
            blocking_dict = {('F', '7'): [('L', 0, 1), ('J', 0, -1)],
                             ('F', 'F'): [('L', 0, 1), ('J', 0, -1)],
                             ('F', '-'): [('L', 0, 1), ('J', 0, -1)],
                             ('|', '7'): [('L', 0, 1), ('J', 0, -1)],
                             ('|', 'F'): [('L', 0, 1), ('J', 0, -1)],
                             ('|', '-'): [('L', 0, 1), ('J', 0, -1)],
                             ('7', 'F'): [('L', 0, 1), ('J', 0, -1)],
                             ('7', '7'): [('L', 0, 1), ('J', 0, -1)],
                             ('7', '-'): [('L', 0, 1), ('J', 0, -1)],
                             ('F', '|'): [('7', 1, 0), ('J', -1, 0)],
                             ('F', 'F'): [('7', 1, 0), ('J', -1, 0)],
                             ('F', 'L'): [('7', 1, 0), ('J', -1, 0)],
                             ('-', '|'): [('7', 1, 0), ('J', -1, 0), ('F', 1, -1), ('L', -1, -1)],
                             ('-', 'L'): [('J', -1, 0), ('7', 1, 0)],
                             ('-', 'F'): [('J', -1, 0), ('7', 1, 0)],
                             ('L', '|'): [('J', -1, 0), ('7', 1, 0)],
                             ('L', 'F'): [('J', -1, 0), ('7', 1, 0)],
                             ('L', 'L'): [('J', -1, 0), ('7', 1, 0)],
                             ('F', '|'): [('J', -1, 0), ('7', 1, 0)],
                             ('F', 'F'): [('J', -1, 0), ('7', 1, 0)],
                             ('F', 'L'): [('J', -1, 0), ('7', 1, 0)]}
            blocking_matched_traces = blocking_dict[(trace, trace_dict[position_to_check][0])]
            obstruction_neighbors = []
            for blocked_trace, dr, dc in blocking_matched_traces:
                position_to_check_2 = (position_1[0] + dr, position_1[1] + dc)
                if position_to_check_2[0] < 0 or position_to_check_2[0] > ir_max or position_to_check_2[1] < 0 or position_to_check_2[1] > ic_max:
                    continue
                if position_to_check_2 not in trace_dict:
                    if position_to_check_2 in obstructions:
                        obstruction_neighbors.append(position_to_check_2)
                    continue
                can_reach_position_to_check = False
                for dir, possible_connecting_traces in connection_dict[trace_dict[position_to_check_2][0]]:
                    if (position_to_check_2[0] + dir[0], position_to_check_2[1] + dir[1]) == position_to_check:
                        can_reach_position_to_check = True
                        break
            if can_reach_position_to_check:
                return (ir, ic), trace, position_1, blocked_trace
            

            continue #det kan bli loopar!, behöver fler villkor för att anv block...

        continue #verkar som behöver mer restrictions, (ir,ic) = (3,110) gör att blir fel sen
        return (ir, ic), trace, position_1, matching_set.pop()
        # trace_connected_to_trace_at_position_1 = trace_dict[position_to_check][0]
        
        # # måste kolla om är blockad om ej matchar, kanske även ovan
        # for _, possible_traces_from_position_to_check in connection_dict[trace_connected_to_trace_at_position_1]:
        #     possible_trace_connections_from_position_to_check.intersection(connections_to_check)
        #     1
        # if trace_dict[position_to_check][0] not in connections_to_check: # does the known trace match any of the possible traces that 
        #     continue
        1
    #     if position_1 not in trace_dict or trace_dict[position_1][0] not in possible_connections_1[1]:
    #         continue
    #     position_2 = (possible_connections_2[0][0] + ir, possible_connections_2[0][1] + ic)
    #     if position_2 not in trace_dict or trace_dict[position_2][0] not in possible_connections_2[1]:
    #         continue
    #     print_time = trace_time_dict[trace] * (1 + ir + 1000 * ic)
    #     position = (ir, ic)
    #     matched = True
    #     break
    # if not matched:
    #     for possible_blocks_1, possible_blocks_2, trace in blocking_list:
    #         ir_ = possible_blocks_1[0][0] + ir
    #         ic_ = possible_blocks_1[0][1] + ic
    #         if (ir_ >= 0 and ir_ <= ir_max) and (ic_ >= 0 and ic_ <= ic_max) and rows[ir_][ic_] not in possible_blocks_1[1]:
    #             continue
    #         ir_ = possible_blocks_2[0][0] + ir
    #         ic_ = possible_blocks_2[0][1] + ic
    #         if (ir_ >= 0 and ir_ <= ir_max) and (ic_ >= 0 and ic_ <= ic_max) and rows[ir_][ic_] not in possible_blocks_2[1]:
    #             continue
    #         print_time = trace_time_dict[trace] * (1 + ir + 1000 * ic)
    #         position = (ir, ic)
    #         break
    return None, None, None, None

count = 0
while True:
    in_dict_1 = set()
    in_dict_2 = set()
    in_dict_3 = set()
    in_dict_4 = set()
    in_dict_5 = set()
    for ir, ic in damaged_traces:
        position = (ir, ic)
        if position == (3, 110):
            1
        iric, trace_at_iric, connected_position, trace_at_connected_position = search_2(ir, ic)
        if iric:
            break
    if not iric:
        break
    count += 1
    get_print_time = lambda trace, ir, ic: trace_time_dict[trace] * (1 + ir + 1000 * ic)
    trace_dict[iric] = (trace_at_iric, get_print_time(trace_at_iric, ir, ic))
    trace_dict[connected_position] = (trace_at_connected_position, get_print_time(trace_at_connected_position, ir, ic))
    damaged_traces.remove(iric)
    damaged_traces.remove(connected_position)
print(len(in_dict_1-set(trace_dict.keys())))
print(len(in_dict_2-set(trace_dict.keys())))
print(len(in_dict_3-set(trace_dict.keys())))
print(len(in_dict_4-set(trace_dict.keys())))
print(len(in_dict_5-set(trace_dict.keys())))
print(len(in_dict_6-set(trace_dict.keys())))
fixed_traces = set()
while True:
    damaged_traces -= fixed_traces
    fixed_traces = set()
    for ir, ic in damaged_traces:
        position = (ir, ic)
        position, trace, print_time = search_1(ir, ic)
        if position:
            trace_dict[position] = [trace, print_time]
            fixed_traces.add(position)
            rows[ir][ic] = trace
    if not fixed_traces:
        break

1

# # part 2 loop
# while True:
#     fixed_traces = set()
#     for ir, ic in damaged_traces:
#         position = (ir, ic)
#         if position in trace_dict or position in obstructions:
#             continue
#         matched = False
#         for possible_connections_1, possible_connections_2, trace in connection_list:
#             position_1 = (possible_connections_1[0][0] + ir, possible_connections_1[0][1] + ic)
#             if position_1 not in trace_dict or trace_dict[position_1][0] not in possible_connections_1[1]:
#                 continue
#             position_2 = (possible_connections_2[0][0] + ir, possible_connections_2[0][1] + ic)
#             if position_2 not in trace_dict or trace_dict[position_2][0] not in possible_connections_2[1]:
#                 continue
#             print_time = trace_time_dict[trace] * (1 + ir + 1000 * ic)
#             position = (ir, ic)
#             trace_dict[position] = [trace, print_time]
#             fixed_traces.add(position)
#             matched = True
#             rows[ir][ic] = trace
#             break
#         if (ir, ic) == p_stop:
#             1
#         if not matched:
#             for possible_blocks_1, possible_blocks_2, trace in blocking_list:
#                 # print(trace)
#                 ir_ = possible_blocks_1[0][0] + ir
#                 ic_ = possible_blocks_1[0][1] + ic
#                 if (ir_ >= 0 and ir_ <= ir_max) and (ic_ >= 0 and ic_ <= ic_max) and rows[ir_][ic_] not in possible_blocks_1[1]:
#                     continue
#                 ir_ = possible_blocks_2[0][0] + ir
#                 ic_ = possible_blocks_2[0][1] + ic
#                 if (ir_ >= 0 and ir_ <= ir_max) and (ic_ >= 0 and ic_ <= ic_max) and rows[ir_][ic_] not in possible_blocks_2[1]:
#                     continue
#                 print_time = trace_time_dict[trace] * (1 + ir + 1000 * ic)
#                 position = (ir, ic)
#                 trace_dict[position] = [trace, print_time]
#                 fixed_traces.add(position)
#                 rows[ir][ic] = trace
#                 break
#     print_circuit(trace_dict, ir_max,  ic_max)
#     # 1
#     if not fixed_traces:
#         break

# 1
# """
# F7F-.....7
# |||F..|L..
# ..||FJL-..<(2,4),(2,5)
# ...LJF-..J
# L..7#L..-7
# F..JF-.F7|<(5,3)
# |F7#L..|||<(6,1),(6,8),(6,9)
# |||F...JLJ<(7,1),(7,3),(7,4),(7,7),(7,8),(7,9)
# ||||..---7<(8,1)
# LJLJL----J<(9,1),(9,2),(9,3),(9,4),(9,5)
# """

# # positions = list(trace_dict.keys())
# # new_positions = []
# # for position in positions:
# #     trace = trace_dict[position][0]
# #     for possible_connections in connection_dict[trace]:
# #         position_change, connecting_traces = possible_connections
# #         connection_position = (position[0] + position_change[0], position[1] + position_change[1])
# #         if connection_position not in trace_dict or trace_dict[connection_position][0] not in connecting_traces:
# #             continue
# #         new_positions.append()

# #     1

# """
# # is an obstruction; no traces can pass through this tile.
# . is a damaged trace. A trace clearly was supposed to be here, but you can't tell what shape it needs to be.
# | is a vertical trace. It connects to the tiles above and below it.
# - is a horizontal trace. It connects to its left and right.
# The last four types of tiles are all corner-shaped traces:

#     F connects to the tile below it and the tile to the right.
#     7 connects to the tile below it and the tile to the left.
#     L connects to the tile above it and the tile to the right.
#     J connects to the tile above it and the tile to the left.

# """
# # for p, l in trace_dict.items():
# #     print(p,l)

# sanity = set(trace_dict.keys()).intersection(obstructions)
# if len(sanity) != 0:
#     print('hmm')
#     1

# print_circuit(trace_dict, ir_max, ic_max)
# total_print_time = 0
# for position, trace_info in trace_dict.items():
#     total_print_time += trace_info[-1]
# print(total_print_time)
# 1
# """
# F-7#F7
# L.....
# F..JF.
# L..7..
# F.....
# L-J#LJ


# F7F-.....7
# |||F..|L..
# ..||FJL-..<(2,4),(2,5)
# ...LJF-..J
# L..7#L..-7
# F..JF-.F7|<(5,3)
# |F7#L..|||<(6,1),(6,8),(6,9)
# |||F...JLJ<(7,1),(7,3),(7,4),(7,7),(7,8),(7,9)
# ||||..---7<(8,1)
# LJLJL----J<(9,1),(9,2),(9,3),(9,4),(9,5)
# saknar: ,,()
# """