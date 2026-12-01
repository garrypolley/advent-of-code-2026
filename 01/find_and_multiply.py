from collections import Counter, defaultdict
from math import prod

MOST_COMMON = True
LEAST_COMMON = False


def find_common(list_nums: [int], top_n_length = 3, common=MOST_COMMON):
    counts = Counter[int](list_nums)

    if common:
        return [i[0] for i in counts.most_common(top_n_length)]
    return [i[0] for i in counts.most_common()[:-top_n_length-1:-1]]


def find_common_old(list_nums: [int], top_n_length = 3, common=MOST_COMMON):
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
    return prod(args)

def multiply_old(*args):
    value = -1
    for arg in args:
        if value == -1:
            value = arg
        else:
            value *= arg
    return value


one_list = [1,2,3,4,5, 4, 3, 6, 10, 5, 4]

print(find_common(one_list))

print(multiply(*find_common(one_list)))

with open('./puzzle_input.txt') as data:
    puzzle_data = data.readlines()
    puzzle_data = [int(data) for data in puzzle_data]

# Most common
print(multiply(*(find_common(puzzle_data))))

# Least Common
print(multiply(*(find_common(puzzle_data, common=LEAST_COMMON))))

# Onliners

print()
print("From one liner most common")
print(prod(map(lambda x: int(x[0]), Counter(puzzle_data).most_common(3))))

print()
print("From one liner")
print(prod(map(lambda x: int(x[0]), Counter(puzzle_data).most_common()[:-3-1: -1])))