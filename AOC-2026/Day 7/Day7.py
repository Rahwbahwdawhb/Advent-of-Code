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


non_coordinate_dict = dict()
coordinate_dict = dict()
for instruction in instruction_list:
    parts = instruction.split()
    location = parts[0]
    if parts[2] == "at":
        instruction_dict[location] = ("coordinate", tuple(int(i) for i in parts[3].split(',')))
        coordinate_dict[location] = tuple(int(i) for i in parts[3].split(','))
    elif parts[-2] == "from":
        instruction_dict[location] = ("offset", tuple(int(i) for i in parts[2].split(',')), parts[-1])
        occurrence_dict.setdefault(location, 0)
        occurrence_dict.setdefault(parts[-1], 0)
        occurrence_dict[location] += 1
        occurrence_dict[parts[-1]] += 1

        offset_dict.setdefault(parts[-1], [])
        offset_dict[parts[-1]].append(("offset", tuple(-int(i) for i in parts[2].split(',')), location))

        non_coordinate_dict.setdefault(parts[-1], [])
        non_coordinate_dict.setdefault(location, [])
        non_coordinate_dict[location].append(("offset", tuple(int(i) for i in parts[2].split(',')), parts[-1]))
        non_coordinate_dict[parts[-1]].append(("offset", tuple(-int(i) for i in parts[2].split(',')), location))
    elif parts[2] == "between":
        instruction_dict[location] = ("mid", parts[-3], parts[-1])
        occurrence_dict.setdefault(location, 0)
        occurrence_dict.setdefault(parts[-1], 0)
        occurrence_dict.setdefault(parts[-3], 0)
        occurrence_dict[location] += 1
        occurrence_dict[parts[-1]] += 1
        occurrence_dict[parts[-3]] += 1

        # if parts[-1] in offset_dict:
        #     1
        # if parts[-3] in offset_dict:
        #     1
        mid_dict.setdefault(parts[-1], [])
        mid_dict.setdefault(parts[-3], [])
        mid_dict[parts[-1]].append(("mid_mod", location, parts[-3]))
        mid_dict[parts[-3]].append(("mid_mod", location, parts[-1]))

        non_coordinate_dict.setdefault(parts[-1], [])
        non_coordinate_dict.setdefault(parts[-3], [])
        non_coordinate_dict.setdefault(location, [])
        non_coordinate_dict[parts[-1]].append(("mid_mod", location, parts[-3]))
        non_coordinate_dict[parts[-3]].append(("mid_mod", location, parts[-1]))
        non_coordinate_dict[location].append(("mid", parts[-3], parts[-1]))
# for p, inst in instruction_dict.items():
#     print(p, inst)

m = 0
for p, count in occurrence_dict.items():
    m = max(m, count)
maxis = set()
for p, count in occurrence_dict.items():
    if count == m:
        maxis.add(p)

location = "SHOVEL"

def find_coordinate(location):
    instruction = instruction_dict[location]
    match instruction[0]:
        case "coordinate":
            return instruction[1]
        case "offset":
            reference_coordinate = find_coordinate(instruction[2])
            return (reference_coordinate[0] + instruction[1][0], reference_coordinate[1] + instruction[1][1])
        case "mid":
            reference_coordinate_1 = find_coordinate(instruction[1])
            reference_coordinate_2 = find_coordinate(instruction[2])
            return ((reference_coordinate_1[0] + reference_coordinate_2[0])//2, (reference_coordinate_1[1] + reference_coordinate_2[1])//2)

print(str(find_coordinate("SHOVEL")).strip("()").replace(' ',''))

# offset_instructions = set()
# mid_instructions = set()
# history=[]
# def find_coordinate_2(location):
#     history.append(location)
#     try:
#         instruction = instruction_dict[location]
#         match instruction[0]:
#             case "coordinate":
#                 return instruction[1]
#             case "offset":
#                 reference_coordinate = find_coordinate_2(instruction[2])
#                 return (reference_coordinate[0] + instruction[1][0], reference_coordinate[1] + instruction[1][1])
#             case "mid":
#                 reference_coordinate_1 = find_coordinate_2(instruction[1])
#                 reference_coordinate_2 = find_coordinate_2(instruction[2])
#                 return ((reference_coordinate_1[0] + reference_coordinate_2[0])//2, (reference_coordinate_1[1] + reference_coordinate_2[1])//2)
#             case "mid_mod":
#                 print("have to implement")
#                 1
#     except:
#         if location in mid_dict:
#             for instruction in mid_dict[location]:
#                 if (location, instruction) not in mid_instructions:
#                     mid_instructions.add((location, instruction))
#                     if instruction[1] == 'X' or instruction[2] == 'X':
#                         continue
#                     reference_coordinate_1 = find_coordinate_2(instruction[1])
#                     reference_coordinate_2 = find_coordinate_2(instruction[2])
#                     # mid_dict[parts[-3]].append(("mid_mod", location, parts[-1]))
#                     return (2*reference_coordinate_1[0] - reference_coordinate_2[0], 2*reference_coordinate_1[1] - reference_coordinate_2[1])
#             print("mid_mod not working")
#             1
#         if location in offset_dict:
#             for instruction in offset_dict[location]:
#                 if (location, instruction) not in offset_instructions:
#                     offset_instructions.add((location, instruction))
#                     if instruction[2] == 'X':
#                         continue
#                     reference_coordinate = find_coordinate_2(instruction[2])
#                     return (reference_coordinate[0] + instruction[1][0], reference_coordinate[1] + instruction[1][1])
#             print("offset not working")
#             1
#         else:
#             print("bajs")

# def find_coordinate_3(location, non_coordinate_dict):
#     if location in coordinate_dict:
#         return coordinate_dict[location]
#     instructions = non_coordinate_dict[location]
#     while instructions:
#         instruction = instructions.pop()
#         match instruction[0]:
#             case "offset":
#                 reference_coordinate = find_coordinate_3(instruction[2], non_coordinate_dict)
#                 if not reference_coordinate:
#                     continue
#                 coordinate = (reference_coordinate[0] + instruction[1][0], reference_coordinate[1] + instruction[1][1])
#                 coordinate_dict[location] = coordinate
#                 return coordinate
#             case "mid":
#                 reference_coordinate_1 = find_coordinate_3(instruction[1], non_coordinate_dict)
#                 if not reference_coordinate_1:
#                     continue
#                 reference_coordinate_2 = find_coordinate_3(instruction[2], non_coordinate_dict)
#                 if not reference_coordinate_2:
#                     continue
#                 coordinate = ((reference_coordinate_1[0] + reference_coordinate_2[0])//2, (reference_coordinate_1[1] + reference_coordinate_2[1])//2)
#                 coordinate_dict[location] = coordinate
#                 return coordinate
#             case "mid_mod":
#                 reference_coordinate_1 = find_coordinate_3(instruction[1], non_coordinate_dict)
#                 if not reference_coordinate_1:
#                     continue
#                 reference_coordinate_2 = find_coordinate_3(instruction[2], non_coordinate_dict)
#                 if not reference_coordinate_2:
#                     continue
#                 coordinate = (2*reference_coordinate_1[0] - reference_coordinate_2[0], 2*reference_coordinate_1[1] - reference_coordinate_2[1])
#                 coordinate_dict[location] = coordinate
#                 return coordinate
# def find_coordinate_4(location, prior_location, operation, non_coordinate_dict, visited = set()):
#     if location in coordinate_dict:
#         return coordinate_dict[location]
#     state = (location, prior_location, operation)
#     if state in visited:
#         return
#     visited.add(state)
#     instructions = non_coordinate_dict[location]
#     for instruction in instructions:
#         match instruction[0]:
#             case "offset":
#                 reference_coordinate = find_coordinate_4(instruction[2], location, "offset", non_coordinate_dict, visited)
#                 if not reference_coordinate:
#                     continue
#                 coordinate = (reference_coordinate[0] + instruction[1][0], reference_coordinate[1] + instruction[1][1])
#                 coordinate_dict[location] = coordinate
#                 return coordinate
#             case "mid":
#                 reference_coordinate_1 = find_coordinate_4(instruction[1], location, "mid", non_coordinate_dict, visited)
#                 if not reference_coordinate_1:
#                     continue
#                 reference_coordinate_2 = find_coordinate_4(instruction[2], location, "mid", non_coordinate_dict, visited)
#                 if not reference_coordinate_2:
#                     continue
#                 coordinate = ((reference_coordinate_1[0] + reference_coordinate_2[0])//2, (reference_coordinate_1[1] + reference_coordinate_2[1])//2)
#                 coordinate_dict[location] = coordinate
#                 return coordinate
#             case "mid_mod":
#                 reference_coordinate_1 = find_coordinate_4(instruction[1], location, "mid_mod", non_coordinate_dict, visited)
#                 if not reference_coordinate_1:
#                     continue
#                 reference_coordinate_2 = find_coordinate_4(instruction[2], location, "mid_mod", non_coordinate_dict, visited)
#                 if not reference_coordinate_2:
#                     continue
#                 coordinate = (2*reference_coordinate_1[0] - reference_coordinate_2[0], 2*reference_coordinate_1[1] - reference_coordinate_2[1])
#                 coordinate_dict[location] = coordinate
#                 return coordinate

# d1 = {k: v + [] for k, v in non_coordinate_dict.items()}
# v1 = find_coordinate_4("X", None, "", d1)
# 1
# # v1 = find_coordinate_3("X", d1)
# # print(str(v1).strip("()").replace(' ',''))
# # hm=[]
# # for key in list(non_coordinate_dict.keys())[::-1]:
# #     d1 = {k: v + [] for k, v in non_coordinate_dict.items()}
# #     v1 = find_coordinate_3(key, d1)
# #     print(v1, len(coordinate_dict))
# #     if not v1:
# #         hm.append(key)
# hm=[]
# for key in list(non_coordinate_dict.keys())[::-1]:
#     d1 = {k: v + [] for k, v in non_coordinate_dict.items()}
#     v1 = find_coordinate_4(key, None, "", d1)
#     print(v1, len(coordinate_dict))
#     if not v1:
#         hm.append(key)

# def find_coordinate(location):
#     try:
#         instruction = instruction_dict[location]
#         match instruction[0]:
#             case "coordinate":
#                 return instruction[1]
#             case "offset":
#                 reference_coordinate = find_coordinate(instruction[2])
#                 if not reference_coordinate[0]:
#                     return reference_coordinate
#                 return (reference_coordinate[0] + instruction[1][0], reference_coordinate[1] + instruction[1][1])
#             case "mid":
#                 reference_coordinate_1 = find_coordinate(instruction[1])
#                 if not reference_coordinate_1[0]:
#                     return reference_coordinate_1
#                 reference_coordinate_2 = find_coordinate(instruction[2])
#                 if not reference_coordinate_2[0]:
#                     return reference_coordinate_2
#                 return ((reference_coordinate_1[0] + reference_coordinate_2[0])//2, (reference_coordinate_1[1] + reference_coordinate_2[1])//2)
#     except:
#         return (False, location)

# # find_coordinate("X")
# 1