import os
import math
os.chdir(os.path.dirname(__file__))
file = 'input.txt'
with open(file) as f:
    data_list = f.read().strip().split('\n')

# Example data
# g="""
# Seed: abcde
# Password start: 60
# Password length: 8
# """
# data_list = g.strip().split('\n')

get_part = lambda line : line.split(':')[-1].strip()
pw_seed = get_part(data_list[0])
pw_seed_length = len(pw_seed)
pw_start = int(get_part(data_list[1])) - 1 # convert to index starting from 0
pw_length = int(get_part(data_list[2]))
pw_end = pw_start + pw_length

# Part 1, follow instructions and create look up table for which letters that
# all indices up to the maximum one map to
N = 0
pw_dict = {i: ch for i, ch in enumerate(pw_seed)}
current_index = len(pw_seed)
while current_index < pw_end:
    letters = []
    for i in range(N + 1):
        letters.append(pw_dict[N + i])
    for letter in letters[::-1]:
        pw_dict[current_index] = letter
        current_index += 1
    N += 1
pw_list = []
for i in range(pw_start, pw_start + pw_length):
    pw_list.append(pw_dict[i])
print("1st:",''.join(pw_list))

# Part 2, look up tables were too slow to generate, found rules for how the
# indices corresponding to the seed letters were mapped for arbitrary values of
# step N. This was done by associating the seed indices associated with each step
# to a container, that holds the indices (I1) in the entire sequence (counted from the
# start of the seed) and as well as the indices that I1 would map to if the order of the
# indices were not reversed for each step, e.g.:
# seed (represented by its indices instead of letters): 0, 1, 2, 3, 4
# container 0: 5 -> 0
# container 1: 6 -> 1, 7 -> 2
# container 2: 8 -> 2, 9 -> 3, 10 -> 4
# 
# the number of elements in each container grows as a finite sum over positive integers:
# sum(n) n:1->N = N*(N+1)/2 => N^2+N-2*sum(n) = 0 => N = -1/2+sqrt(2*sum(n)+1/4)
# n corresponds to letter_index - seed_length, such that step N = 0 will correspond to
# container 0 as defined above. Using floor of N gives the container index that letter_index
# is located in.
# 
# The start index (in I1) in each container is given by:
# start_index = N*(N+1)/2 + seed_length
# 
# The last index in each set can be found by adding the container index (=N) to the
# start index.
# 
# To account for reversing, the second set of indices (not I1) can be reversed when paired
# with indices from I1.
# 
# The seed letter that an arbitrary letter index corresponds to can thus be determined by:
# 1. Find which N that the letter index is located in.
# 2. Check how many steps from the highest index within the continaer (I1) that the letter index
#    is and count that many steps from the lowest index within the container.
# 3. Use the index from 2. to find the next container (i.e. repeat 1.).
# 4. Repeat 1.-3. until encountering an index that is less than the lowest index (I1) in container 0.
#    This index corresponds to the seed index and should not be reversed.

get_N = lambda letter_index: math.floor(-1/2 + (2 * (letter_index - pw_seed_length) + 1/4)**.5)
get_container_start_index = lambda N: N * (N + 1) // 2 + pw_seed_length

pw_start += 100000000000000
pw_list = []
lowest_container_start_index = get_container_start_index(0)
for letter_index in range(pw_start, pw_start + pw_length):
    while letter_index >= lowest_container_start_index:
        N = get_N(letter_index)
        container_start_index = get_container_start_index(N)
        # container_start_index + N gives the highest index in the container
        # subtracting by letter_index gives how many steps away from the highest index that
        # the letter is due to the reversing of the characters in each container, the highest
        # index actually maps to the index that the lowest index in the container is pointing
        # to, so add the offset from the highest index to the lowest index (=N).
        letter_index = container_start_index + N - letter_index + N
    pw_list.append(pw_seed[letter_index])
print("2nd:",''.join(pw_list))