
# Setup our known pairs to start for testing
from modulefinder import test
from os import minor


set_zero = ("rgbrgbrgbr", 3)
set_one = ("?rv", 2)
set_two = ("o??v???y", 5)
set_three = ("??bg?v??", 4)
set_four = ("??b?????", 1)
set_five = ("???", 1)

first_set_list = [
    set_zero,
    set_one,
    set_two,
    set_three,
    set_four,
    set_five
]
expected_total = sum([n[1] for n in first_set_list])

def get_min_instruction_count(instruction) -> int:
    return 0

def test_instruction(instruction_set, name="unknown"):
    instruction, expected_number = instruction_set
    min_number = get_min_instruction_count(instruction)

    if expected_number == min_number:
        print(f"Instruction successful: {name=}")
    else:
        print(f"You done messed up: expected {expected_number=} but got: {min_number}")

def test_instructions(instruction_sets, expected_total):
    for instruction_set in instruction_sets:
        test_instruction(instruction_set)

    total_count = sum([get_min_instruction_count(instruction_set[0]) for instruction_set in instruction_sets])

    if total_count != expected_total:
        print(f"Counts are off: expected {expected_total=} but got {total_count=}")
    else:
        print("You did it.")

# Run tests
test_instructions(first_set_list, expected_total)
