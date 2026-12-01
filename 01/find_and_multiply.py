from collections import defaultdict

MOST_COMMON = True
LEAST_COMMON = False


def find_common(list_nums: [int], top_n_length = 3, common=MOST_COMMON):
    counts = defaultdict[int, int](lambda: 0)

    # convert to int just to be sure
    list_nums = [int(i) for i in list_nums]

    for num in list_nums:
        counts[num] += 1

    all_values_by_value = []
    for key, value in counts.items():
        all_values_by_value.append((value, (key, value)))

    sorted_values = sorted(all_values_by_value, key=lambda x: x[0], reverse=common)

    to_return_values = sorted_values[:top_n_length]

    return [value[1][0] for value in to_return_values]

def multiply(*args):
    value = -1
    for arg in args:
        if value == -1:
            value = arg
        else:
            value *= arg
    return value


one_list = [1,2,3,4,5, 4, 3, 6, 10, 5, 4]

# print(find_most_common(one_list))

# print(multiply(*find_common(one_list)))

with open('./puzzle_input.txt') as data:
    puzzle_data = data.readlines()

# Most common
print(multiply(*(find_common(puzzle_data))))

# Least Common
print(multiply(*(find_common(puzzle_data, common=LEAST_COMMON))))