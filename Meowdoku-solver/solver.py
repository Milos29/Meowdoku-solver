import image
import copy


def place_cat(matrix, n, i, j):
    matrix[i][j] = -2

    if i >= 0:
        if j > 0:
            j1 = j - 1
            if i > 0:
                matrix[i][j1] = -1
            while j1 >= 0:
                matrix[i][j1] = -1
                j1 -= 1

        if j < n - 1:
            j1 = j + 1
            if i > 0:
                matrix[i - 1][j1] = -1
            while j1 < n:
                matrix[i][j1] = -1
                j1 += 1

        i1 = i - 1
        while i1 >= 0:
            matrix[i1][j] = -1
            i1 -= 1

    if i < n - 1:
        if j > 0:
            matrix[i + 1][j - 1] = -1

        if j < n - 1:
            matrix[i + 1][j + 1] = -1

        i1 = i + 1
        while i1 < n:
            matrix[i1][j] = -1
            i1 += 1


def can_place_cat(matrix, n, i, j):
    if matrix[i][j] < 0:
        return False

    if i >= 0:
        if j > 0:
            if i > 0:
                if matrix[i - 1][j - 1] == -2:
                    return False
                if j < n - 1 and matrix[i - 1][j + 1] == -2:
                    return False
            j1 = j - 1
            while j1 >= 0:
                if matrix[i][j1] == -2:
                    return False
                j1 -= 1

        if j < n - 1:
            j1 = j + 1
            while j1 < n:
                if matrix[i][j1] == -2:
                    return False
                j1 += 1

        i1 = i - 1
        while i1 >= 0:
            if matrix[i1][j] == -2:
                return False
            i1 -= 1

    if i < n - 1:
        if j > 0:
            if matrix[i + 1][j - 1] == -2:
                return False

        if j < n - 1:
            if matrix[i + 1][j + 1] == -2:
                return False

        i1 = i + 1
        while i1 < n:
            if matrix[i1][j] == -2:
                return False
            i1 += 1

    return True


def backtracking(matrix, n, m, row, answer):
    if row == n:
        print("FINAL MATRIX")
        image.print_matrix(matrix, n)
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


def solve(matrix, cats):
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


def invalidate_row_except_color(matrix, n, row, color):
    changed = False
    for i in range(n):
        if matrix[row][i] != color and matrix[row][i] != -1:
            matrix[row][i] = -1
            changed = True
    return changed


def invalidate_column_except_color(matrix, n, column, color):
    changed = False
    for i in range(n):
        if matrix[i][column] != color and matrix[i][column] != -1:
            matrix[i][column] = -1
            changed = True
    return changed


def invalidate_color_except_row(matrix, row, tiles):
    changed = False
    for tile in tiles:
        if tile[0] != row and matrix[tile[0]][tile[1]] != -1:
            matrix[tile[0]][tile[1]] = -1
            changed = True
    return changed


def invalidate_color_except_column(matrix, column, tiles):
    changed = False
    for tile in tiles:
        if tile[1] != column and matrix[tile[0]][tile[1]] != -1:
            matrix[tile[0]][tile[1]] = -1
            changed = True
    return changed


def eliminate_tiles(matrix, n, tiles, placed, color):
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
            changed +=invalidate_color_except_column(matrix, i, tiles)
        if c == nt:
            changed+=invalidate_column_except_color(matrix, n, i, color)

    return changed != 0


def eliminate(matrix, n, placed):
    changed = True
    while changed:
        changed = False
        color_to_tiles = {}

        for i in range(n):
            for j in range(n):
                color = matrix[i][j]
                if color >= 0:
                    color_to_tiles[color] = color_to_tiles.get(color, []) + [(i, j)]

        for color in sorted(color_to_tiles.keys(), key=lambda x: len(color_to_tiles[x])):
            changed = eliminate_tiles(matrix, n, color_to_tiles[color], placed, color) or changed


def solve1(matrix, cats):
    n = len(matrix)
    m = {}

    print("SOLVING")
    for cat in cats:
        cat_color = matrix[cat[0]][cat[1]]
        place_cat(matrix, n, *cat)
        m[cat_color] = 1

    placed = []
    eliminate(matrix, n, placed)
    print("Matrix after eliminating")
    image.print_matrix(matrix, n)
    print("Placed cats", placed)

    answer = backtracking(matrix, n, m, 0, placed)
    print(answer)
    return answer
