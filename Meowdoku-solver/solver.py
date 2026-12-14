import copy

import util
from util import print_matrix

"""

Each column and row and color has exactly one cat in it.
There are no 2 cats with Manhattan distance of 2 or less.

After placing cat c, cells marked with x cannot contain a cat anymore:
. . . x . . .
. . . x . . .
. . x x x . .
x x x c x x x
. . x x x . .
. . . x . . .
. . . x . . .


In a matrix, values correspond to:
   -2   - placed cat
   -1   - cell a cat cannot be placed on
i, i>=0 - empty cell of color i that can be occupied by a cat 
"""


def place_cat(matrix: list[list[int]], n: int, i: int, j: int) -> None:
    """
    Places a cat at given coordinates (i, j) and invalidates tiles that cannot
    hold a cat anymore.
    """
    matrix[i][j] = -2

    if i >= 0:
        if j > 0:
            if i > 0:
                matrix[i - 1][j - 1] = -1
            for j1 in range(j - 1, -1, -1):
                matrix[i][j1] = -1

        if j < n - 1:
            if i > 0:
                matrix[i - 1][j + 1] = -1

            for j1 in range(j + 1, n):
                matrix[i][j1] = -1

        for i1 in range(i - 1, -1, -1):
            matrix[i1][j] = -1

    if i < n - 1:
        if j > 0:
            matrix[i + 1][j - 1] = -1

        if j < n - 1:
            matrix[i + 1][j + 1] = -1

        for i1 in range(i + 1, n):
            matrix[i1][j] = -1


def place_starting_cat(matrix: list[list[int]], n: int, i: int, j: int) -> None:
    color = matrix[i][j]
    place_cat(matrix, n, i, j)

    for r in range(n):
        for c in range(n):
            if matrix[r][c] == color:
                matrix[r][c] = -1


def can_place_cat(matrix: list[list[int]], n: int, i: int, j: int) -> bool:
    """
    Checks if a cat can be placed at given coordinates (i, j).
    """
    if matrix[i][j] < 0:
        return False

    if i >= 0:
        if j > 0:
            if i > 0 and matrix[i - 1][j - 1] == -2:
                return False

            for j1 in range(j - 1, -1, -1):
                if matrix[i][j1] == -2:
                    return False

        if j < n - 1:
            if i > 0 and matrix[i - 1][j + 1] == -2:
                return False

            for j1 in range(j + 1, n):
                if matrix[i][j1] == -2:
                    return False

        for i1 in range(i - 1, -1, -1):
            if matrix[i1][j] == -2:
                return False

    if i < n - 1:
        if j > 0 and matrix[i + 1][j - 1] == -2:
            return False

        if j < n - 1 and matrix[i + 1][j + 1] == -2:
            return False

        for i1 in range(i + 1, n):
            if matrix[i1][j] == -2:
                return False

    return True


def backtracking(matrix: list[list[int]], n: int, m: dict[int, int], row: int, answer: list[tuple[int, int]]) \
        -> list[tuple[int, int]] | None:
    """
    Returns a matrix that follows all the puzzle's rules
    or None if the solution doesn't exist
    """
    if row == n:
        print("FINAL MATRIX")
        print_matrix(matrix, n)
        return answer

    if -2 in matrix[row]:
        # print("skipped row", row)
        return backtracking(matrix, n, m, row + 1, answer)

    for j in range(n):
        v = matrix[row][j]
        # print("rj", row, j)
        # print(m)
        if m.get(v, -1) == -1 and can_place_cat(matrix, n, row, j):
            m[v] = 1
            answer.append((row, j))
            matrix_copy = copy.deepcopy(matrix)
            place_cat(matrix_copy, n, row, j)
            ans = backtracking(matrix_copy, n, m, row + 1, answer)
            if ans is not None:
                return ans
            answer.pop()
            m.pop(v)

    return None


def solve_slow(matrix: list[list[int]], cats: list[tuple[int, int]]) -> list[tuple[int, int]] | None:
    """
    Returns a list of cats to place to complete the puzzle
    or None if the solution doesn't exist.
    Only uses backtracking.
    """
    n = len(matrix)
    m = {}
    print("SOLVING")
    for cat in cats:
        cat_color = matrix[cat[0]][cat[1]]
        place_cat(matrix, n, *cat)
        m[cat_color] = 1

    answer = backtracking(matrix, n, m, 0, [])
    print(answer)
    return answer


def invalidate_row_except_color(matrix: list[list[int]], n: int, row: int, color: int) -> bool:
    changed = False
    for i in range(n):
        if matrix[row][i] != color and matrix[row][i] != -1:
            matrix[row][i] = -1
            changed = True
    return changed


def invalidate_column_except_color(matrix: list[list[int]], n: int, column: int, color: int) -> bool:
    changed = False
    for i in range(n):
        if matrix[i][column] != color and matrix[i][column] != -1:
            matrix[i][column] = -1
            changed = True
    return changed


def invalidate_color_except_row(matrix: list[list[int]], row: int, tiles: list[tuple[int, int]]) -> bool:
    changed = False
    for tile in tiles:
        if tile[0] != row and matrix[tile[0]][tile[1]] != -1:
            matrix[tile[0]][tile[1]] = -1
            changed = True
    return changed


def invalidate_color_except_column(matrix: list[list[int]], column: int, tiles: list[tuple[int, int]]) -> bool:
    changed = False
    for tile in tiles:
        if tile[1] != column and matrix[tile[0]][tile[1]] != -1:
            matrix[tile[0]][tile[1]] = -1
            changed = True
    return changed


def eliminate_color(matrix: list[list[int]], n: int, tiles: list[tuple[int, int]],
                    placed: list[tuple[int, int]], color: int) -> bool:
    """
    Invalidates fields and places obvious cats if it detects them.
    Only for certain color
    """
    if len(tiles) == 1:
        placed.append(tiles[0])
        place_cat(matrix, n, *tiles[0])
        return True

    rows = [0] * n
    columns = [0] * n

    nt = len(tiles)

    for tile in tiles:
        rows[tile[0]] += 1
        columns[tile[1]] += 1

    changed = 0

    for i in range(n):
        r = rows[i]

        if r == n:
            changed += invalidate_color_except_row(matrix, i, tiles)
        if r == nt:
            changed += invalidate_row_except_color(matrix, n, i, color)

    for i in range(n):
        c = columns[i]

        if c == n:
            changed += invalidate_color_except_column(matrix, i, tiles)
        if c == nt:
            changed += invalidate_column_except_color(matrix, n, i, color)

    return changed != 0


def eliminate(matrix: list[list[int]], n: int, placed: list[tuple[int, int]]) -> None:
    """
    Invalidates fields and places obvious cats if it detects them.
    """
    changed = 1
    while changed > 0:
        changed = 0
        color_to_tiles = {}

        for i in range(n):
            for j in range(n):
                color = matrix[i][j]
                if color >= 0:
                    color_to_tiles[color] = color_to_tiles.get(color, []) + [(i, j)]

        for color in sorted(color_to_tiles.keys(), key=lambda x: len(color_to_tiles[x])):
            changed += eliminate_color(matrix, n, color_to_tiles[color], placed, color)


def solve(matrix: list[list[int]], cats: list[tuple[int, int]]) -> list[tuple[int, int]] | None:
    """
    Returns a list of cats to place to complete the puzzle
    or None if the solution doesn't exist.
    Invalidates fields and places obvious cats if it detects them and then does backtracking.
    """
    n = len(matrix)
    m = {}

    print("SOLVING")
    for cat in cats:
        cat_color = matrix[cat[0]][cat[1]]
        place_starting_cat(matrix, n, *cat)
        m[cat_color] = 1

    placed = []
    eliminate(matrix, n, placed)
    print("Matrix after eliminating")
    print_matrix(matrix, n)
    print("Placed cats", placed)

    answer = backtracking(matrix, n, m, 0, placed)
    print(answer)
    return answer
