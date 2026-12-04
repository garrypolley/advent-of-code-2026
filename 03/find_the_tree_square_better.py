from dataclasses import dataclass
from math import sqrt
from turtle import right

@dataclass
class Point:
    x: int
    y: int

    def is_valid(self):
        return self.x >= 0 and self.y >= 0

    def distance(self, other: 'Point') -> float:
        # https://en.wikipedia.org/wiki/Euclidean_distance
        # sqrt of (x2 - x1) + (y2 - y1)
        return sqrt((other.x - self.x) + (other.y - self.y))

@dataclass
class Square:
    top_left: Point
    top_right: Point
    bottom_left: Point
    bottom_right: Point

    @property
    def sorted_equal(self):
        return sorted([self.top_left, self.top_right, self.bottom_left, self.bottom_right])

    @property
    def is_valid(self):
        all_positive = all([point.is_valid for point in self.sorted_equal])
        top_distance = self.top_left.distance(self.top_right)
        left_distance = self.top_left.distance(self.bottom_left)
        right_distance = self.top_right.distance(self.bottom_right)
        bottom_distance = self.bottom_left.distance(self.bottom_right)
        return all_positive and (top_distance == left_distance == right_distance == bottom_distance)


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


def text_to_points(string_start: str, target="#") -> [Point]:
    string_array = string_start.split('\n')
    points = []
    for row_num, row in enumerate(string_array):
        for col_num, letter in enumerate(row):
            if letter == target:
                points.append(Point(x=row_num, y=col_num))
    return points

def get_squares(points: [Point], starting_point=Point) -> [Square]:
    # First gather all equally distance options one vertex away
    top_left_distance_map = {}
    for point in points:
        top_left_distance_map[point] = starting_point.distance(point)

    # Get values, we need two of the same
    for point, distance in top_left_distance_map.items():
        if distance == 2:






def count_squares(points) -> 0:
    return 0

def test_points(expected_count: int, points: [Point], matrix_num=1):
    count = count_squares(points)
    if expected_count == count:
        print(f"Matrix Correct: {matrix_num}")
        # print(f"All Trees: {all_trees= }")
    else:
        print(f"Expected: {expected_count=} instead got {count=}")
        print(f"matrix not correct {matrix_num}: \n{points=}")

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
    test_points(1, ex, "#", n)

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
    test_points(6, ex, "#", n)

print("5 matrix")
test_points(5, """#.###
.##.#
##.##
.#.#.
.##.#""", "#", 1)

print("196 matrix")
test_points(196, """#######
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
print(count_squares(text_to_points(puzzle_data))[0])

# New tests

