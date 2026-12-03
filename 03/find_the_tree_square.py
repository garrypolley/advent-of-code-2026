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

def get_letter_safe(matrix, row, col) -> str | None:
    try:
        return matrix[row][col]
    except IndexError:
        return None


class Square:
    top_left: (int, int)
    top_right: (int, int)
    bottom_left: (int, int)
    bottom_right: (int, int)

    def __init__(self, t_left, t_right, b_left, b_right) -> None:
        self.top_left = t_left
        self.top_right = t_right
        self.bottom_left = b_left
        self.bottom_right = b_right

        self.sorted_equal = sorted([self.top_left, self.top_right, self.bottom_left, self.bottom_right])

    @property
    def is_valid(self):
        is_valid = True
        for x, y in self.sorted_equal:
            if x < 0:
                is_valid = False
            if y < 0:
                is_valid = False

        return is_valid


    def __eq__(self, other):
        if isinstance(other, Square):
            return self.sorted_equal == other.sorted_equal
        else:
            return False

    def __ne__(self, other):
        return not self.__eq__(other)

    def __hash__(self):
        return hash(str(self.sorted_equal))

    def __str__(self) -> str:
        return "".join([str(i) for i in self.sorted_equal])

    def __repr__(self) -> str:
        return str(self)


def count_trees_by_start(matrix:[[str]] = None, to_count_letter="#", start_row_position=0, start_column_position=0, start_squares=None):
    if matrix is None:
        matrix = [[]]
    # Means no squares start from this location
    if matrix[start_row_position][start_column_position] != to_count_letter or start_column_position >= (len(matrix) -1):
        return 0, []

    known_squares = start_squares if start_squares is not None else set()
    for real_row_num, matrix_row in enumerate(matrix):
        for column, letter in enumerate(matrix_row):
            # Now check if we've got a square from our start to this letter in the row
            # Also don't break out the matrix
            if letter == to_count_letter:
                top_left_row = start_row_position
                top_left_column = start_column_position
                if (top_left_letter := get_letter_safe(matrix, top_left_row, top_left_column)) is None:
                    continue

                top_right_row = real_row_num
                top_right_column = column
                if (top_right_letter := get_letter_safe(matrix, top_right_row, top_right_column)) is None:
                    continue

                row_distance = top_right_row - top_left_row
                column_distance = top_right_column - top_left_column

                bottom_left_row = top_left_row + column_distance
                bottom_left_column = top_left_column - row_distance

                bottom_right_row =  top_right_row + column_distance
                bottom_right_column = top_right_column - row_distance

                top_left = (top_left_row, top_left_column)
                top_right = (top_right_row, top_right_column)
                bottom_left = (bottom_left_row, bottom_left_column)
                bottom_right = (bottom_right_row, bottom_right_column)
                coordinates = (
                    top_left,
                    top_right,
                    bottom_left,
                    bottom_right
                )

                # All shared starts
                all_points = set(coordinates)
                if len(all_points) != 4:
                    continue

                # Invalid locations
                if top_left_row == len(matrix) - 1:
                    continue

                if top_right_row == len(matrix) -1:
                    continue

                # if top_right_column == 4 and top_right_row == 0:
                #     breakpoint()

                # if top_left == (1, 4) and top_right == (4, 6):
                #     # print(coordinates)
                #     for row in matrix:
                #         print(row)
                #     breakpoint()

                # # we cannot go negative
                # if row_distance < 0 or column_distance < 0 or bottom_left_row < 0 or bottom_right_row < 0:
                #     continue

                # # We require point correctness
                # if top_left_column > top_right_column or top_right_row < top_left_row or bottom_left_column > top_left_column or top_right_row < bottom_left_row:
                #     continue

                if (bottom_left_letter := get_letter_safe(matrix, bottom_left_row, bottom_left_column)) is None:
                    continue

                if (bottom_right_letter := get_letter_safe(matrix, bottom_right_row, bottom_right_column)) is None:
                    continue

                # if all are equal to the count letter we have a square.
                letters = [top_left_letter, top_right_letter, bottom_left_letter, bottom_right_letter]

                if all(map(lambda x: x == to_count_letter, letters)):
                    possible_square = Square(*coordinates)
                    if possible_square.is_valid:
                        known_squares.add(possible_square)

    return len(known_squares), known_squares


def count_trees(matrix: [[str]], to_count_letter="#"):
    total_count = 0
    # Go over each row and call the count_trees_by_start, that'll give us our total count
    known_squares = set()
    for row_num, row in enumerate(matrix):
        for col_num, _ in enumerate(row):
            _, new_squares = count_trees_by_start(matrix, to_count_letter=to_count_letter, start_row_position=row_num, start_column_position=col_num, start_squares=known_squares)
            for new_square in new_squares:
                new_squares.add(new_square)
    print(total_count)
    return len(known_squares), known_squares

def test_matrix(expected_count: int, matrix: str,  to_count_letter="#", matrix_num=1):
    count, all_trees = count_trees(matrix=string_to_matrix(matrix), to_count_letter=to_count_letter)
    if expected_count == count:
        print(f"Matrix Correct: {matrix_num}")
        # print(f"All Trees: {all_trees= }")
    else:
        print(f"Expected: {expected_count=} instead got {count=}")
        print(f"matrix not correct {matrix_num}: \n{matrix}")
        print(f"All Trees: {all_trees=}")

# First one square matrix
one_square = """#...#
.....
.....
.....
#...#"""

one_square_two = """.#...
....#
.....
#....
...#."""

one_square_three = """..#..
.....
#...#
.....
..#.."""

one_square_four = """....#..
.......
#......
.......
......#
.......
..#...."""

expected_ones = [
    one_square,
    one_square_two,
    one_square_three,
    one_square_four
]

# test_matrix(1, one_square)

print("1 matrix")
for n, ex in enumerate(expected_ones, start=1):
    test_matrix(1, ex, "#", n)

# matrix squares
six_one = """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""

six_two = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""

ex_six = [
    six_one,
    six_two
]

print("6 matrix")
for n, ex in enumerate(ex_six, start=1):
    test_matrix(6, ex, "#", n)

print("5 matrix")
test_matrix(5, """#.###
.##.#
##.##
.#.#.
.##.#""", "#", 1)

print("196 matrix")
test_matrix(196, """#######
#######
#######
#######
#######
#######
#######""", "#", 1)

# Do the puzzle
with open('./puzzle_input.txt') as f:
    puzzle_data = ''.join(f.readlines())


print("Result is:")
print(count_trees(string_to_matrix(puzzle_data))[0])

# New tests

