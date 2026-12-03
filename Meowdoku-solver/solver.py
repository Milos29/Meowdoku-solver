import image
import copy


def place_cat(matrix, n, i, j):
    matrix[i][j] = -2

    if i >= 0:
        if j > 0:
            j1 = j - 1
            while j1 >= 0:
                matrix[i][j1] = -1
                j1 -= 1

        if j < n - 1:
            j1 = j + 1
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
