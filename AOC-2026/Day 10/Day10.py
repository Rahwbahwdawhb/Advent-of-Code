import os
from bisect import insort
os.chdir(os.path.dirname(__file__))
file = 'input.txt'
# file = 'ex.txt'
with open(file) as f:
    regions = f.read().strip().split('\n\n')

# regions="""###################
# #@#...#@....#@....#
# #.#.#.#.###.#.#####
# #...#.#.#.#.#.#...#
# #.#####.#.#.#.#.#.#
# #....S#...#S#...#S#
# ###################
# """.strip().split('\n\n')

# regions="""#########################
# #@..#...#@....#.#@......#
# #.#.#.#.#.#####.#.#.#####
# #.#...#.#.#.....#.#.....#
# #.#######.#.###.#.#####.#
# #...#...#.#...#.#.#...#.#
# #.#.#.###.###.#.#.###.#.#
# #.#....S#.....#S#...#..S#
# #########################
# """.strip().split('\n\n')

min_steps_product = 1
for region in regions:
    robot_positions = []
    shelter_positions = set()
    crystal_positions = set()
    for ir, row in enumerate(region.strip().split('\n')):
        for ic, ch in enumerate(row):
            if ch == '@':
                robot_positions.append((ir, ic))
                continue
            if ch == 'S':
                shelter_positions.add((ir, ic))
                continue
            if ch == '#':
                crystal_positions.add((ir, ic))

    # part 1
    min_region_steps = 0
    for start_position in robot_positions:
        to_visit = [(0, start_position)]
        visited = set()
        while True:
            steps, position = to_visit.pop()
            if position in shelter_positions:
                break
            visited.add(position)
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                possible_position = (position[0] + dr, position[1] + dc)
                if possible_position not in visited and possible_position not in crystal_positions:
                    insort(to_visit, (steps + 1, possible_position), key=lambda x: -x[0])
        min_region_steps += steps
    # print(min_region_steps)
    min_steps_product *= min_region_steps
    # part 2
    
    def position_state(positions):
        return tuple(sorted(positions, key=lambda x: (x[0], x[1])))
    initial_position_state = position_state(robot_positions)
    target_position_state = position_state(shelter_positions)
    def get_distance(position_state):
        d = 0
        for (rt, ct), (rp, cp) in zip(target_position_state, position_state):
            d += abs(rt - rp) + abs(ct - cp)
        return d
    # states_to_try = [((get_distance(initial_position_state), 0, initial_position_state), '', set(), 0)]
    states_to_try = [((get_distance(initial_position_state), (0, position_state(initial_position_state))), '', 0)]
    will_visit = set()
    min_steps_product = 1
    while True:
        # search_state, path, unique_position_states, repeated_penalty = states_to_try.pop()
        search_state, path, result_penalty = states_to_try.pop()
        if path == "RRRRDLLLLDDDDRRUURRDD":
            1
        distance = search_state[0]
        steps, current_position_state = search_state[1]
        # visited.add(search_state[1])
        # distance, steps, current_position_state = search_state
        # steps, current_position_state = search_state
        # print(distance, steps, current_position_state, path)
        # print(distance, steps, current_position_state)
        # print(steps, current_position_state, path)
        if current_position_state == target_position_state:
            break
        for dr, dc, dir in [(1, 0, 'D'), (-1, 0, 'U'), (0, 1, 'R'), (0, -1, 'L')]:
            new_positions = []
            for ir, ic in current_position_state:
                position = (ir + dr, ic + dc)
                if position in crystal_positions:
                    position = (ir, ic)
                new_positions.append(position)
            # new_position_state = (steps + 1, position_state(new_positions))
            new_position_state = position_state(new_positions)
            repeated_penalty += 0 if new_position_state not in will_visit else 1 #borde applyas för varje robot separat
            # unique_position_states.add(new_position_state)
            # new_state_step = ((get_distance(new_position_state)*steps*(1 + repeated_penalty), steps + 1, new_position_state), path + dir, unique_position_states, repeated_penalty)
            # new_search_state = (get_distance(new_position_state)*steps, steps + 1, new_position_state)
            # if new_position_state[1] not in will_visit:
            if new_position_state not in will_visit:
                will_visit.add(new_position_state[1])
            # insort(states_to_try, new_state_step, key=lambda x: (-x[0][0], -x[0][1]))
                # new_search_state = (get_distance(new_position_state)*steps, steps + 1, new_position_state)
                new_state_step = ((get_distance(new_position_state[1])*.1+steps, new_position_state), path + dir)
                insort(states_to_try, new_state_step, key=lambda x: (-x[0][1][0], -x[0][0]))
                # insort(states_to_try, new_state_step, key=lambda x: (-x[0][1][0]))
                # insort(states_to_try, new_state_step, key=lambda x: (-x[0][1]))
    min_steps_product *= steps
    print(steps)
    1
print(min_steps_product)
1
"""
m alla stag: 28*
ej ngn regl för att ej två kan vara på samma ruta

köra fler shortest paths individuellt å matcha antal steg/paths?


35
62
42
111
571
48932352000

31
26
38
98
530
48932352000
"""
#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
