import os
import numpy as np
os.chdir(os.path.dirname(__file__))
file = 'input.txt'
# file = 'ex.txt'
with open(file) as f:
    connection_list = f.read().strip().split('\n')

# Idea for part 1 is to store the lights in a dict with keys that correspond
# to the number of connections that those lights have. The ones in the corners
# will only have 2. If they are turned off, then new "corner lights" will appear
# (from lights that were directly connected to the previous corners). Update the
# dict when a light changes its number of connections. By continously turning off
# "corner lights", the number of lights with 4 connections will gradually be reduced
# until only the center one remains, so stop at that point.
number_of_connections_dict = {i: set() for i in range(1,5)}
class Light:
    def __init__(self, id):
        self.id = id
        self.connected_lights = set()
        self.initially_connected_lights = set()
        self.number_of_connections = 0
    def add_connection(self, connected_light):
        self.connected_lights.add(connected_light)
        self.initially_connected_lights.add(connected_light)
        if self.number_of_connections > 0:
            number_of_connections_dict[self.number_of_connections].remove(self)
        self.number_of_connections += 1
        number_of_connections_dict[self.number_of_connections].add(self)
    def remove_connection(self, light_to_remove):
        self.connected_lights.remove(light_to_remove)
        number_of_connections_dict[self.number_of_connections].remove(self)
        self.number_of_connections -= 1
        # As lights are turned off from every corner of the grid toward the center,
        # eventually, there will be occurrences when lights along the midlines will be
        # prompted to turn off from two directions, for e.g. the center column when the
        # lights in its adjecent columns are turned off, its connection count thus drops
        # to 0
        if self.number_of_connections == 0:
            return
        number_of_connections_dict[self.number_of_connections].add(self)
    def disconnect_from_neighbors(self):
        for connected_light in self.connected_lights:
            connected_light.remove_connection(self)
        number_of_connections_dict[self.number_of_connections].remove(self)
    def assign_position(self, position):
        self.position = position

light_dict = dict()
for connections in connection_list:
    id, connected_ids = connections.split('-')
    light_dict.setdefault(id, Light(id))
    for connected_id in connected_ids.split(','):
        light_dict.setdefault(connected_id, Light(connected_id))
        light_dict[id].add_connection(light_dict[connected_id])
        light_dict[connected_id].add_connection(light_dict[id])
# Part 1
# Keep turning off "corner lights" with 2 connections until there's only one light with
# 4 connections left, which has to be the one in the center
while len(number_of_connections_dict[4]) > 1:
    # New set needed as when turning off a light that's connected to another light with 3 neighbors,
    # that light will instead have 2 neighbors and thus end up in the same set one is popping from
    # which remove all lights
    current_dual_connected_lights = {light for light in number_of_connections_dict[2]}
    while current_dual_connected_lights:
        light = current_dual_connected_lights.pop()
        light.disconnect_from_neighbors()
center_id = number_of_connections_dict[4].pop().id
print("1st:", center_id)
# Part 2
# The idea is to assign positions to lights in the four different quadrants by using the two adjacent
# squares that are the closest to the center. The center position is given position (0, 0) and two of
# its connected lights which share a common light (that is not the center light) is arbitrarily assigned
# to lie in north and west directions. Their common light will be in the northwest direction and can be
# considered to lie along a diagonal that is parallel with a diagonal drawn from north to west. North and
# with the northwest light, the light next to west (in the west direction) can be found by checking which
# of the lights that west is connected to that is connected to a light that in turn is connected to
# northwest. The light above north can be found in the same manner. These last two lights and northwest
# together form a diagonal. This new diagonal is used to locate the next set of diagonal lights by starting
# from e.g. the new westmostly identified light and northwest, and then for northwest and the new northmostly
# identified light. After these have resulted in new diagonal lights, the next westmost and northmost lights
# are found in the same manner as when the current westmost/northmost lights were found with the diagonal
# northwest light, but now instead using the diagonal lights that were identified first and last in the next
# diagonal. The same procedure is then repeated for the other quadrants. The identified lights are assigned
# positions by adding positive or negative increments depending on the quadrant, a step to north/west/east/south
# changes the position by (-1, 0)/(0, -1)/(0, 1)/(1, 0) and diagonal lights' positions are determined from the
# two positions of the two lights that are used to identify them.
#
# With all lights having assigned positions, the signs of the row and the column separations between the positions
# for lights 1 and 2 and the corresponding reference positions from the instructions are checked to identify if a
# rotation and any flips are necessary.After that, the necessary rotations and flips as well as the offset are then applied to
# light 2026 to get the result.
def find_diagonal_light(light_1, light_2, lights_with_positions):
    common_light = light_1.initially_connected_lights.intersection(light_2.initially_connected_lights) - lights_with_positions
    if common_light:
        return common_light.pop()
    return None
def find_edge_light(edge_light, diagonal_light, lights_with_positions):
    for light in diagonal_light.initially_connected_lights:
        if light in lights_with_positions:
            continue
        common_light = light.initially_connected_lights.intersection(edge_light.initially_connected_lights) - lights_with_positions
        if common_light:
            return common_light.pop()
def position_lights_in_quadrant(prior_diagonals, position_update_axis_1, position_update_axis_2, lights_with_positions):
    while prior_diagonals:
        next_diagonals = []
        for i in range(len(prior_diagonals) - 1):
            neighbor_axis_1 = prior_diagonals[i]
            neighbor_axis_2 = prior_diagonals[i + 1]
            diagonal = find_diagonal_light(neighbor_axis_1, neighbor_axis_2, lights_with_positions)
            diagonal.assign_position((neighbor_axis_1.position[0], neighbor_axis_2.position[1]))
            lights_with_positions.add(diagonal)
            next_diagonals.append(diagonal)
        if next_diagonals:
            next_neighbor_axis_1 = find_edge_light(prior_diagonals[0], next_diagonals[0], lights_with_positions)
            if next_neighbor_axis_1:
                next_diagonals.insert(0,next_neighbor_axis_1)
                next_neighbor_axis_1.assign_position((prior_diagonals[0].position[0] + position_update_axis_1[0], prior_diagonals[0].position[1] + position_update_axis_1[1]))
                lights_with_positions.add(next_neighbor_axis_1)
                next_neighbor_axis_2 = find_edge_light(prior_diagonals[-1], next_diagonals[-1], lights_with_positions)
                next_neighbor_axis_2.assign_position((prior_diagonals[-1].position[0] + position_update_axis_2[0], prior_diagonals[-1].position[1] + position_update_axis_2[1]))
                lights_with_positions.add(next_neighbor_axis_2)
                next_diagonals.append(next_neighbor_axis_2)
        prior_diagonals = next_diagonals

center_light = light_dict[center_id]
center_light.assign_position((0, 0))
lights_with_positions = {center_light}
north = None
for light_1 in center_light.initially_connected_lights:
    for light_2 in center_light.initially_connected_lights:
        if light_1 == light_2:
            continue
        northwest = find_diagonal_light(light_1, light_2, lights_with_positions)
        if northwest:
            north = light_1
            break
    if north:
        break
west = light_2
to_be_assigned_directions = center_light.initially_connected_lights - {north, west}
maybe_east = to_be_assigned_directions.pop()
diagonal = find_diagonal_light(maybe_east, north, lights_with_positions)
if diagonal:
    east = maybe_east
    south = to_be_assigned_directions.pop()
else:
    south = maybe_east
    east = to_be_assigned_directions.pop()
for light, position in zip([north, east, south, west],
                           [(-1, 0), (0, 1), (1, 0), (0, -1)]):
    light.assign_position((position[0], position[1]))
    lights_with_positions.add(light)
# Loop through all quadrants to assign positions
for prior_diagonals, position_update_axis_1, position_update_axis_2 in zip([[south, east], [south, west], [north, east], [north, west]],
                                             [(1, 0), (1, 0), (-1, 0), (-1, 0)],
                                             [(0, 1), (0, -1), (0, 1), (0, -1)]):
    lights_with_positions_ = {l for l in lights_with_positions}
    position_lights_in_quadrant(prior_diagonals, position_update_axis_1, position_update_axis_2, lights_with_positions_)
# Find rotations and offset to apply
correct = dict()
current = dict()
for id, position in zip(['1', '2', '3'], [(47,30), (29,59), (56,35)]):
    correct[id] = np.array(position)
    current[id] = np.array(light_dict[id].position)
correct_diff = correct['2'] - correct['1']
current_diff = current['2'] - current['1']
if abs(current_diff[0]) == abs(correct_diff[0]):
    rotation = np.array([[1, 0],[0, 1]])
elif abs(current_diff[0]) == abs(correct_diff[1]):
    rotation = np.array([[0,-1],[1,0]])
new_1 = rotation@current['1']
new_diff = rotation@current['2'] - new_1
position_light_2026 = rotation@light_dict["2026"].position
for i, d in enumerate(new_diff):
    temp = np.array([1, 1])
    if d != correct_diff[i]:
        temp[i] *= -1
    position_light_2026 *= temp
corrective_offset = correct['1'] - new_1
print("2nd:", str(position_light_2026 + corrective_offset).strip("[]").replace(' ', ','))