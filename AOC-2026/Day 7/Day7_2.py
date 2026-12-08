import os
os.chdir(os.path.dirname(__file__))
file = 'input.txt'
# file = 'ex.txt'
with open(file) as f:
    instruction_list = f.read().strip().split('\n')
occurrence_dict = dict()
instruction_dict = dict()

mid_dict = dict()
offset_dict = dict()

class Location:
    def __init__(self, label):
        self.label = label


instruction_dict = dict()
non_coordinate_dict = dict()
coordinate_dict = dict()

lhs = set()
rhs = set()
for instruction in instruction_list:
    parts = instruction.split()
    location = parts[0]
    lhs.add(location)
    if parts[2] == "at":
        instruction_dict[location] = ("coordinate", tuple(int(i) for i in parts[3].split(',')))
        coordinate_dict[location] = tuple(int(i) for i in parts[3].split(','))
    elif parts[-2] == "from":
        instruction_dict[location] = ("offset", tuple(int(i) for i in parts[2].split(',')), parts[-1])
        non_coordinate_dict.setdefault(parts[-1], [])
        non_coordinate_dict.setdefault(location, [])
        non_coordinate_dict[location].append(("offset", tuple(int(i) for i in parts[2].split(',')), parts[-1]))
        non_coordinate_dict[parts[-1]].append(("offset", tuple(-int(i) for i in parts[2].split(',')), location))
        rhs.add(parts[-1])
    elif parts[2] == "between":
        instruction_dict[location] = ("mid", parts[-3], parts[-1])
        non_coordinate_dict.setdefault(location, [])
        non_coordinate_dict.setdefault(parts[-1], [])
        non_coordinate_dict.setdefault(parts[-3], [])
        non_coordinate_dict[parts[-1]].append(("mid_mod", location, parts[-3]))
        non_coordinate_dict[parts[-3]].append(("mid_mod", location, parts[-1]))
        non_coordinate_dict[location].append(("mid", parts[-3], parts[-1]))
        rhs.add(parts[-1])
        rhs.add(parts[-3])

only_on_rhs = rhs - lhs - set(coordinate_dict.keys())
def substitute_only_rhs(location, visited = set()):
    for instruction in non_coordinate_dict[location]:
        # if instruction[0] in visited:
        #     continue
        # visited.add(instruction[0])

        #9.20, saad el zanati
        if location in visited:
            continue
        visited.add(location)
        match instruction[0]:
            case "offset":
                if instruction[-1] in only_on_rhs:
                    substituted_instruction = substitute_only_rhs(instruction[-1], visited)
                    return ("offset", instruction[1], substituted_instruction)
                return instruction
            case "mid_mod":
                if instruction[1] in only_on_rhs:
                    instruction_1 = substitute_only_rhs(instruction[1], visited)
                else:
                    instruction_1 = instruction[1]
                if instruction[2] in only_on_rhs:
                    instruction_2 = substitute_only_rhs(instruction[2], visited)
                else:
                    instruction_2 = instruction[2]
                return ("mid_mod", instruction_1, instruction_2)
            case "mid":
                if instruction[1] in only_on_rhs:
                    instruction_1 = substitute_only_rhs(instruction[1], visited)
                else:
                    instruction_1 = instruction[1]
                if instruction[2] in only_on_rhs:
                    instruction_2 = substitute_only_rhs(instruction[2], visited)
                else:
                    instruction_2 = instruction[2]
                return ("mid", instruction_1, instruction_2)

# t = next(iter(only_on_rhs))
substitute_only_rhs("JJVFB", set())
res = substitute_only_rhs("WQJ", set())
substitute_dict = dict()
mhm=[]
nones = []
equals = []
others = [] #alla en gång i rhs
for location in only_on_rhs:
    sub = substitute_only_rhs(location, set())
    if "None" in str(sub):
        locations_1 = set(non_coordinate_dict[location][0][1:])
        try:
            locations_2 = set(non_coordinate_dict[location][1][1:])
            equals.append(locations_1.symmetric_difference(locations_2))
        except:
            others.append(location)
        nones.append(location)
        continue
    if not sub:
        mhm.append(location)
        continue
    substitute_dict[location] = sub


# Unpack substitute
def unpack_substitute(location):
    instruction = substitute_dict[location]
    for part in instruction[1:]:
        if isinstance(part, tuple):
            1
        elif isinstance(part, str):
            if instruction[1] in coordinate_dict:
                return coordinate_dict[instruction[1]]
            instruction_dict[instruction[1]] #has to be here because in lhs
        else:
            print("something wrong")
            1
unpack_substitute("FRM")
1


s=0
for e in equals:
    for ee in e:
        if ee in lhs:
            s+=1
            substitute_dict[(e-{ee}).pop()] = ("replace", instruction_dict[ee])
            break
        elif ee in substitute_dict:
            substitute_dict[ee] = ("replace", substitute_dict[ee])
            substitute_dict[(e-{ee}).pop()] = ("replace", substitute_dict[ee])
            break
def substitute_search(location):
    substitute_dict[location]
    1
location = "X"
def instruction_dict_search(location):
    instruction = instruction_dict[location]
    if instruction[0] == "offset":
        if instruction[2] in instruction_dict:
            instruction_ = instruction_dict_search(instruction[2])
            return ("offset", instruction_)
        elif instruction[2] in substitute_dict:
            substitute_search(instruction[2])
        else:
            print("shouldn't be here 1")
            1
    elif instruction[0] == "mid":
        if instruction[1] in instruction_dict:
            instruction_1 = instruction_dict_search(instruction[1])
        elif instruction[1] in substitute_dict:
            substitute_search(instruction[1])
        else:
            print("shouldn't be here 2")
            1
        if instruction[2] in instruction_dict:
            instruction_2 = instruction_dict_search(instruction[2])
        elif instruction[2] in substitute_dict:
            substitute_search(instruction[2])
        else:
            print("shouldn't be here 3")
            1
        return ("mid", instruction_1, instruction_2)
instruction_dict_search("X")
# lhs == set(instruction_dict.keys())
"WQJ",'HHPDHQ','NP'
for location in only_on_rhs:
    instruction = non_coordinate_dict[location]
    1
set().symmetric_difference
visited = set()
def find_coordinate_3(location, non_coordinate_dict):
    visited.add(location)
    if location in coordinate_dict:
        return coordinate_dict[location]
    instructions = non_coordinate_dict[location]
    while instructions:
        instruction = instructions.pop()
        match instruction[0]:
            case "offset":
                reference_coordinate = find_coordinate_3(instruction[2], non_coordinate_dict)
                if not reference_coordinate:
                    continue
                coordinate = (reference_coordinate[0] + instruction[1][0], reference_coordinate[1] + instruction[1][1])
                coordinate_dict[location] = coordinate
                return coordinate
            case "mid":
                reference_coordinate_1 = find_coordinate_3(instruction[1], non_coordinate_dict)
                if not reference_coordinate_1:
                    continue
                reference_coordinate_2 = find_coordinate_3(instruction[2], non_coordinate_dict)
                if not reference_coordinate_2:
                    continue
                coordinate = ((reference_coordinate_1[0] + reference_coordinate_2[0])//2, (reference_coordinate_1[1] + reference_coordinate_2[1])//2)
                coordinate_dict[location] = coordinate
                return coordinate
            case "mid_mod":
                reference_coordinate_1 = find_coordinate_3(instruction[1], non_coordinate_dict)
                if not reference_coordinate_1:
                    continue
                reference_coordinate_2 = find_coordinate_3(instruction[2], non_coordinate_dict)
                if not reference_coordinate_2:
                    continue
                coordinate = (2*reference_coordinate_1[0] - reference_coordinate_2[0], 2*reference_coordinate_1[1] - reference_coordinate_2[1])
                coordinate_dict[location] = coordinate
                return coordinate

d = {k: l + [] for k, l in non_coordinate_dict.items()}
v = find_coordinate_3("SHOVEL", d)
non_coordinate_dict_2 = dict()
for location, instructions in non_coordinate_dict.items():
    if location not in visited:
        non_coordinate_dict_2[location] = instructions

visited = set()
for key in non_coordinate_dict_2.keys():
    d = {k: l + [] for k, l in non_coordinate_dict_2.items()}
    v = find_coordinate_3(key, d)
    print(len(coordinate_dict))

for key in non_coordinate_dict.keys():
    d = {k: l + [] for k, l in non_coordinate_dict.items()}
    v = find_coordinate_3(key, d)
1