
import enum
from typing import Any


def string_to_matrix(string: str) -> [[str]]:
    matrix = []
    new_row = []
    for letter in string:
        if letter != '\n':
            new_row.append(letter)
        else:
            matrix.append(new_row)
            new_row=[]
    if new_row != []:
        matrix.append(new_row)
    # breakpoint()
    return matrix

class RowPoints:
    start: {int}
    end: {int}

    def distance(self):
        return self.start + self.end


def count_trees_by_start(matrix:[[str]] = None, to_count_letter="#", start_row_position=0, start_column_position=0):
    if matrix is None:
        matrix = [[]]
    # Means no squares start from this location
    if matrix[start_row_position][start_column_position] != to_count_letter or start_column_position >= len(matrix):
        return 0

    matrix_row = matrix[start_row_position]
    count = 0
    for distance, letter in enumerate(matrix_row[start_column_position+1:], start=1):
        # Can't leave the matrix
        if distance >= (len(matrix) - start_row_position):
            continue

        # Now check if we've got a square from our start to this letter in the row
        # Also don't break out the matrix
        if letter == to_count_letter:
            bottom_left_letter = matrix[start_row_position + distance][start_column_position]
            bottom_right_letter = matrix[start_row_position + distance][start_column_position + distance]

            # breakpoint()

            if bottom_left_letter == to_count_letter and bottom_right_letter == to_count_letter:
                count += 1

    return count


def count_trees(matrix: [[str]], to_count_letter="#"):
    total_count = 0
    # Go over each row and call the count_trees_by_start, that'll give us our total count
    for row_num, row in enumerate(matrix):
        for col_num, _ in enumerate(row):
            total_count+=count_trees_by_start(matrix, to_count_letter=to_count_letter, start_row_position=row_num, start_column_position=col_num)
    return total_count

def test_matrix(expected_count: int, matrix: str,  to_count_letter="#", matrix_num=1):
    count = count_trees(matrix=string_to_matrix(matrix), to_count_letter=to_count_letter)
    if expected_count == count:
        print(f"Matrix Correct: {matrix_num}")
    else:
        print(f"Expected: {expected_count=} instead got {count=}")
        print(f"matrix not correct {matrix_num}: \n{matrix}")

# First one square matrix
one_square = """#...#
.....
.....
.....
#...#"""

one_square_two = """.#..#
.....
.....
.#..#
....."""

one_square_three = """.....
.....
.##..
.##..
....."""

one_square_four = """#.###
.##.#
##.##
.#.#.
.##.#"""

expected_ones = [
    one_square,
    one_square_two,
    one_square_three,
    one_square_four
]

# test_matrix(1, one_square)

for n, ex in enumerate(expected_ones, start=1):
    test_matrix(1, ex, "#", n)

# Do the puzzle
with open('./puzzle_input.txt') as f:
    puzzle_data = ''.join(f.readlines())

print("Result is:")
print(count_trees(string_to_matrix(puzzle_data)))
