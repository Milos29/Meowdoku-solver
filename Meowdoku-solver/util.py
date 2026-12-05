def print_matrix(matrix: list[list[int]], n: int) -> None:
    for i in range(n):
        for j in range(n):
            print(f"{matrix[i][j]:3d}", end=" ")
        print()
    print()


def print_cats(cats: list[tuple[int, int]]) -> None:
    print("CATS")
    for cat in cats:
        print(cat, end=" ")
    print()