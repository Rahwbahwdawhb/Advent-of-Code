import os
import bisect
os.chdir(os.path.dirname(__file__))
file = 'input.txt'
with open(file) as f:
    id_list = f.read().strip().split('\n')

id_dict = dict()
for id in id_list:
    if id in id_dict:
        id_dict[id] += 1
    else:
        id_dict[id] = 1
id_tuple_list = []
for id, count in id_dict.items():
    bisect.insort(id_tuple_list, (count, id))

product_1 = 1
product_2 = 1
id_set = set()
for i in range(3):
    back_index = -(i+1)
    product_1 *= int(id_tuple_list[back_index][-1])
    product_2 *= int(id_tuple_list[i][-1])
print("1st:", product_1)
print("2nd:", product_2)