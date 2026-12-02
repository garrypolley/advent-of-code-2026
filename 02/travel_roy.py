"""
Seems like we can do something akin to memoize distance calculations...

https://docs.python.org/3/builtins/stdtypes.html#range -- feels like I can just use range and a custom sequence?

Or maybe

https://docs.python.org/3/builtins/stdtypes.html#generator-types
"""

from collections import Counter


order = ['r', 'o', 'y', 'g', 'b', 'v']
order_max = order * 2

def compute_single_distance(start, end):
    new_index = order_max.index(start)
    new_order = order_max[new_index:]
    # print(f"New order is: {new_order=}")
    distance = new_order.index(end)
    # print(f"Distance is: {distance} for letters {start=}, {end=}")
    return distance if distance > 0 else len(order)


def compute_total_distance(word, start_letter='r'):
    total_distance = 0
    word_r = f"{start_letter}{word}"
    length_word = len(word_r)
    for index, letter in enumerate(word_r):
        # print(f"We are on letter: {letter}")
        # We are on the final letter
        if index == length_word - 1:
            break
        total_distance+= compute_single_distance(letter, word_r[index+1])
    return total_distance


def create_distance_map() -> dict[str, dict[str, int]]:
    distance_map = {letter: {} for letter in order}
    for letter in order:
        for next_letter in order:
            distance = compute_single_distance(letter, next_letter)
            distance_map[letter][next_letter] = distance
    return distance_map

# Get the distance between any two letters
distance_maps = create_distance_map()

def rearrange_word(word, rearranged_word="", start_letter='r', remaining_letters=None):
    if remaining_letters is None:
        remaining_letters = order.copy()
    letter_counts = Counter(word)
    start_letter_count = letter_counts.pop(start_letter)
    rearranged_word = f"{rearranged_word}{start_letter_count*start_letter}"
    remaining_letters.remove(start_letter)
    counts = {letter:number for (letter, number) in letter_counts.most_common()}

    if len(counts.keys()) == 0:
        return rearranged_word

    max_diff = 0
    next_letter = ""
    for remaining_letter in counts.keys():
        current_diff = distance_maps[start_letter][remaining_letter]
        if current_diff > max_diff:
            next_letter = remaining_letter
            max_diff = current_diff
    word_left = ""
    for key, value in counts.items():
        word_left += f"{key*value}"
    return rearrange_word(word_left,rearranged_word, next_letter, remaining_letters=remaining_letters)


def rearrange_word_and_compute(word):
    new_word = rearrange_word(word)
    return (new_word, compute_total_distance(new_word))


def test_input(expected, string_value):
    if expected == compute_total_distance(string_value):
        print(f"Correct for: {string_value}")
    else:
        print(f"Incorrect for {string_value}. Expected {expected}, but got {compute_total_distance(string_value)}")

def test_input_second_puzzle(expected, string_value):
    (expected_new_word, expected_distance) = expected
    (new_word, distance) = rearrange_word_and_compute(string_value)

    if expected_new_word is None:
        if expected_distance == distance:
            print(f"Correct value for: {string_value}")
        else:
            print(f"Incorrect value for {string_value}, Expected: {expected_distance=} But got {new_word=} and {distance=}")
        return


    if expected_new_word == new_word:
        print(f"Correct value for: {string_value}")

        if expected_distance != distance:
            print(f"Incorrect value for {string_value}, Expected: {expected_distance=} But got {new_word=} and {distance=}")
    else:
        print(f"Incorrect value for {string_value}, Expected: {expected_distance=} But got {new_word=} and {distance=}")

# Trials
test_input(16, "obbvb")
test_input(11, "roygbv")
test_input(30, "vbgyor")
test_input(35, "vvvvvv")

# Do real one
with open('./puzzle_input.txt') as f:
    line = f.readline()

print()
print("The value gotten is:")
print(compute_total_distance(line))
print()

# Do second puzzle
test_input_second_puzzle(("rrbbyy", 32), "rybryb")
test_input_second_puzzle(("rvvvbg", 33), "vrvbvg")
test_input_second_puzzle((None, 55), "groovyyoyo")
test_input_second_puzzle((None, 103), "roygbvroygbvroygbv")

print()

print("Final value for max distance is: ")
print(rearrange_word_and_compute(line)[1])

# So, the program rybryb could be rearranged into rrbbyy, giving a total distance of 32.

# Here are a few more examples:

# The program vrvbvg could be rearranged into rvvvbg, a total distance of 33.
# The program groovyyoyo could be rearranged for a total distance of 55.
# The program roygbvroygbvroygbv could be rearranged for a total distance of 103.
