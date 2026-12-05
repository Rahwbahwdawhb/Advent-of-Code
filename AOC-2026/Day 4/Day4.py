import os
os.chdir(os.path.dirname(__file__))
file = 'input.txt'
# file = 'ex_p2.txt'
with open(file) as f:
    barcodes = f.read().strip().split('\n')

# When the barcode is split into repetitions of a shorter sequence, each
# color in the full barcode will be mapped to a character in the shorter
# sequence. Generate such a map for a barcode of length N and a shorter
# sequence of length max_color_index + 1
def get_index_map(N, max_color_index):
    index_map = dict()
    mapped_index = 0
    for i in range(N):
        index_map[i] = mapped_index
        mapped_index += 1
        if mapped_index > max_color_index:
            mapped_index = 0
    return index_map

# Store calculated maps in case other barcodes of the same length
# would appear later in the data
index_maps_collections = {}
def get_index_map_collection(barcode):
    N = len(barcode)
    if N in index_maps_collections:
        return index_maps_collections[N]
    index_maps_N = dict()
    for i in range(N):
        index_maps_N[i + 1] = get_index_map(N, i)
    index_maps_collections[N] = index_maps_N
    return index_maps_N

# In order for the shorter sequence to work, each known color
# in the full barcode must map onto either the same color in the shorter
# sequence, or onto an unknown (arbitrary choice) color in the shorter
# sequence. The function below uses tabulated index maps if they exist.
def check_barcode(barcode):
    index_maps = get_index_map_collection(barcode)
    known_color_positions = dict()
    for i, c in enumerate(barcode):
        if c == '?':
            continue
        if not c in known_color_positions:
            known_color_positions[c] = []
        known_color_positions[c].append(i)
    N = max(len(known_color_positions), 1) - 1
    works = False
    while not works:
        N += 1
        occupied_positions = dict()
        works = True
        for c, positions in known_color_positions.items():
            for position in positions:
                mapped_position = index_maps[N][position]
                if mapped_position in occupied_positions and occupied_positions[mapped_position] != c:
                    works = False
                    break
                occupied_positions[mapped_position] = c
    return N

min_sum = 0
barcode_2 = ""
for barcode in barcodes:
    min_sum += check_barcode(barcode)
    barcode_2 += barcode
print("1st:", min_sum)

# Same principle as the previous check_barcode-function, but the index_map is
# calculated for each new sequence length that's being tested as index_maps_collections
# would grow too much and also contain lots of entries that are irrelevant (past the shortest
# possible sequence length)
def check_barcode_2(barcode):
    known_color_positions = dict()
    for i, c in enumerate(barcode):
        if c == '?':
            continue
        if not c in known_color_positions:
            known_color_positions[c] = []
        known_color_positions[c].append(i)
    
    works = False
    N = len(barcode)
    max_sequence_index = len(known_color_positions) - 1
    while not works:
        index_map = get_index_map(N, max_sequence_index)
        occupied_positions = dict()
        works = True
        for c, positions in known_color_positions.items():
            for position in positions:
                mapped_position = index_map[position]
                if mapped_position in occupied_positions and occupied_positions[mapped_position] != c:
                    works = False
                    break
                occupied_positions[mapped_position] = c
        max_sequence_index += 1
    return max_sequence_index # due to the last increment, this corresponds to the sequence length

print("2nd:", check_barcode_2(barcode_2))