import os
os.chdir(os.path.dirname(__file__))
file = 'input.txt'
with open(file) as f:
    data_list = f.read().strip().split('\n')

data_list="""acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
""".strip().split('\n')
ans = 3545


class ACC:
    def __init__(self, item_number):
        self.item_number = item_number
        self.acc = self.item_number
        self.instructions = []
        self.instructions_inv = []
        self.history = []
        self.instruction_info = []
    def reset(self, item_number=None):
        if not self.item_number:
            self.acc = self.item_number
        else:
            self.acc = item_number
        self.history = []
    def decrement(self, X):
        self.acc = X - self.acc
    def increment(self, X):
        self.acc += X
    def decrement_return(self, X, acc):
        return X - acc
    def increment_return(self, X, acc):
        return acc + X
    def decrement_inv(self, X, acc):
        return X - acc
    def increment_inv(self, X, acc):
        return acc - X
    def greater_than(self, X, function_to_run):
        if self.acc > X:
            function_to_run()
    def less_than(self, X, function_to_run):
        if self.acc < X:
            function_to_run()
    def add_instruction(self, instruction_row):
        # print(instruction_row)
        instruction_list = instruction_row.split("if")
        if len(instruction_list) == 2:
            instruction, condition = instruction_list
        else:
            instruction = instruction_row
            condition = False
        instruction_parts = instruction.split()
        if instruction_parts[3] == '+':
            instruction_function_1 = lambda : self.increment(int(instruction_parts[-1]))
            instruction_int = int(instruction_parts[-1])
            instruction_function_1_inv = lambda acc: self.increment_inv(instruction_int, acc)
            instruction_function_1_return = lambda acc: self.increment_return(instruction_int, acc)
        elif instruction_parts[3] == '-':
            instruction_function_1 = lambda : self.decrement(int(instruction_parts[2]))
            instruction_int = int(instruction_parts[2])
            instruction_function_1_inv = lambda acc: self.decrement_inv(instruction_int, acc)
            instruction_function_1_return = lambda acc: self.decrement_return(instruction_int, acc)
        else:
            print("shouldn't be here")
        if condition:
            _, operator, limit = condition.split()
            limit = int(limit)
            if operator == '<':
                instruction_function_2 = lambda : self.less_than(limit, instruction_function_1)
                condition_check_inv = lambda x: x < limit
            elif operator == '>':
                instruction_function_2 = lambda : self.greater_than(limit, instruction_function_1)
                condition_check_inv = lambda x: x > limit
            instruction_info = (instruction_parts[3], instruction_int, operator, limit, instruction_function_1_return)
        else:
            instruction_function_2 = instruction_function_1
            condition_check_inv = None
            instruction_info = (instruction_parts[3], instruction_int, None, None, instruction_function_1_return)
        self.instructions.append(instruction_function_2)
        self.instructions_inv.append((instruction_function_1_inv, condition_check_inv))
        self.instruction_info.append(instruction_info)
    def run_instructions(self):
        for instruction in self.instructions:
            instruction()
            self.history.append(self.acc)
        return self.acc
acc = ACC(2026)
for row in data_list:
    acc.add_instruction(row)
print(acc.run_instructions())

"""
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380, 
acc = 4765 - acc if acc < 2382, =2385 or 2384, 2380 or 2381
acc = acc + -1 if acc < 2384, =2385 or 2384, 2386 violates x 2385 violates x
acc = 4769 - acc if acc < 2385, =2385 or 2384
acc = acc + -359, 2385
"""

import numpy as np
lows = [-np.inf]
highs = [np.inf]
N = len(acc.instructions)
for i, (instruction, instruction_info) in enumerate(zip(acc.instructions, acc.instruction_info)):
    instruction_int = instruction_info[1]
    instruction_function = instruction_info[-1]
    if instruction_info[2]:
        limit = instruction_info[-2]
        if instruction_info[2] == '<':
            new_lows = []
            new_highs = []
            for low, high in zip(lows, highs):
                if high < limit and low < limit:
                    new_highs.append(instruction_function(high))
                    new_lows.append(instruction_function(low))
                elif high >= limit and low >= limit:
                    new_highs.append(high)
                    new_lows.append(low)
                elif low < limit and high > limit:
                    new_lows.append(instruction_function(low))
                    new_highs.append(instruction_function(limit - 1))
                    new_lows.append(limit)
                    new_highs.append(high)
                else:
                    print("hmm?")
                    1
        lows = new_lows
        highs = new_highs
    else:
        lows = [instruction_function(low) for low in lows]
        highs = [instruction_function(high) for high in highs]
1
    # if condition_check:
    #     new_values = set()
    #     for value in current_values:
    #         if not condition_check(value):
    #             new_values.add(value)
    #         possible_new_value = instruction(value)
    #         if condition_check(possible_new_value):
    #             new_values.add(possible_new_value)
    # else:
    #     new_values = set()
    #     for value in current_values:
    #         new_values.add(instruction(value))
    # current_values = new_values
    # print(i,N,len(current_values))

# for instruction_row in data_list:
#     instruction_list = instruction_row.split("if")
#     if len(instruction_list) == 2:
#         instruction, condition = instruction_list
#     else:
#         instruction = instruction_row
#     instruction_parts = instruction.split()
#     if instruction_parts[3] == '+':
#         1
#     else:
#         1

inv_instructions = acc.instructions_inv[::-1]
current_values = {2026}
N = len(inv_instructions)
for i, (instruction, condition_check) in enumerate(inv_instructions):
    if condition_check:
        new_values = set()
        for value in current_values:
            if not condition_check(value):
                new_values.add(value)
            possible_new_value = instruction(value)
            if condition_check(possible_new_value):
                new_values.add(possible_new_value)
    else:
        new_values = set()
        for value in current_values:
            new_values.add(instruction(value))
    current_values = new_values
    print(i,N,len(current_values))
1