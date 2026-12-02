import os
os.chdir(os.path.dirname(__file__))
file = 'input.txt'
with open(file) as f:
    program = f.read().strip()

pattern = "roygbv"

c_dict_1 = dict()
c_dict_2 = dict()
for i, c in enumerate(pattern):
    temp_dict_1 = dict()
    temp_dict_2 = dict()
    steps = 0
    while i < 5:
        i +=1
        steps += 1
        temp_dict_1[pattern[i]] = steps
        temp_dict_2[steps] = pattern[i]
    i=0
    while steps < 6:
        steps += 1
        temp_dict_1[pattern[i]] = steps
        temp_dict_2[steps] = pattern[i]
        i += 1
    c_dict_1[c] = temp_dict_1
    c_dict_2[c] = temp_dict_2

position = 'r'
steps_1 = 0
position_dict = dict()
positions_left = set()
for c in program:
    steps_1 += c_dict_1[position][c]
    position = c
    if c in position_dict:
        position_dict[c] += 1
    else:
        position_dict[c] = 1
        positions_left.add(c)
print("1st:",steps_1)

position = 'r'
positions_left.add(position) # Add start position
steps_2 = 0
while positions_left:
    step_dict = c_dict_2[position]
    steps_2 += position_dict[position]*6 # Add number of times one can go to the same position
    positions_left.remove(position) # Remove after visiting the same position all possible times
    test_step = 6
    while test_step > 0: # Find next available position furthest from itself
        possible_position = step_dict[test_step]
        if possible_position in positions_left and possible_position in position_dict:
            position = step_dict[test_step]
            break
        else:
            test_step -= 1
    steps_2 += test_step # Add steps to next position
    position_dict[position] -= 1
print("2nd:",steps_2)