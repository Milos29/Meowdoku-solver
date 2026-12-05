import time

import pyautogui
from PIL import Image

WINDOW_LEFT = 686
WINDOW_RIGHT = 1229
WINDOW_HCENTER = (WINDOW_RIGHT + WINDOW_LEFT) // 2
CATS_WHITE_SPACE = 10
CAT_WIDTH = 33
NEXT_LEVEL_COORD = (WINDOW_HCENTER, 800)
NEXT_LEVEL_COLOR = (241, 147, 32)
COLOR_WHITE = (255, 255, 255)
EPS_DIFF = 20
TILE_SIZE = 0
WHITE_SPACE_SIZE = 0
TILE_STEP = 0
FIRST_CAT_TILE_CENTER = (0, 0)
CAT_COUNTER_Y = 220
FIRST_TILE_Y = 270


def abs_diff(c1, c2):
    return sum(abs(a - b) for a, b in zip(c1, c2))


def equals(c1, c2):
    return abs_diff(c1, c2) <= EPS_DIFF


def go_while_not(screenshot, color, x_start, x_step, y_start, y_step):
    c = (-100, -100, -100)
    x_start -= x_step
    y_start -= y_step
    while not equals(color, c):
        x_start += x_step
        y_start += y_step
        c = screenshot.getpixel((x_start, y_start))
    return x_start, y_start


def go_while_not_h(screenshot, color, x_start, x_step, y_start):
    return go_while_not(screenshot, color, x_start, x_step, y_start, 0)[0]


def go_while_not_v(screenshot, color, x_start, y_start, y_step):
    return go_while_not(screenshot, color, x_start, 0, y_start, y_step)[1]


def go_while(screenshot, color, x_start, x_step, y_start, y_step):
    c = color
    x_start -= x_step
    y_start -= y_step
    while equals(color, c):
        x_start += x_step
        y_start += y_step
        c = screenshot.getpixel((x_start, y_start))
    return x_start, y_start


def go_while_h(screenshot, color, x_start, x_step, y_start):
    return go_while(screenshot, color, x_start, x_step, y_start, 0)[0]


def go_while_v(screenshot, color, x_start, y_start, y_step):
    return go_while(screenshot, color, x_start, 0, y_start, y_step)[1]


def get_number_of_cats(screenshot):
    px_step = 2
    x_right = go_while_not_h(screenshot, COLOR_WHITE, WINDOW_RIGHT, -px_step, CAT_COUNTER_Y)
    x_left = go_while_not_h(screenshot, COLOR_WHITE, WINDOW_LEFT, px_step, CAT_COUNTER_Y)

    cats = (x_right - x_left - 2 * CATS_WHITE_SPACE) // CAT_WIDTH
    print("CAT COUNT", cats)
    return cats


def go_next_level():
    while True:
        time.sleep(0.5)
        pyautogui.click(1182, 77)
        screenshot = pyautogui.screenshot()
        c = screenshot.getpixel(NEXT_LEVEL_COORD)
        # print(c)
        if equals(c, NEXT_LEVEL_COLOR):
            break

    pyautogui.click(NEXT_LEVEL_COORD)
    time.sleep(1)
    pyautogui.click(700, 140)
    time.sleep(0.5)
    pyautogui.click(720, 140, )


def skip_ads():
    while True:
        screenshot = pyautogui.screenshot()
        c = screenshot.getpixel((1120, 982))
        if equals(c, (247, 242, 239)):
            break
        pyautogui.click(720, 69)
        pyautogui.click(728, 69)
        pyautogui.click(1202, 73)
        pyautogui.click(1208, 73)
        time.sleep(0.3)


def get_tile_and_white_line_size(screenshot):
    px_step = 2
    y = FIRST_TILE_Y

    x = go_while_not_h(screenshot, COLOR_WHITE, WINDOW_LEFT, px_step, y)
    x_left = go_while_h(screenshot, COLOR_WHITE, x, px_step, y)
    x_right = go_while_not_h(screenshot, COLOR_WHITE, x_left, px_step, y)
    x_white_left = go_while_not_h(screenshot, COLOR_WHITE, x_right - px_step, 1, y)
    x_white_right = go_while_h(screenshot, COLOR_WHITE, x_white_left, 1, y)
    global TILE_SIZE, WHITE_SPACE_SIZE
    WHITE_SPACE_SIZE = x_white_right - x_white_left
    TILE_SIZE = x_right - x_left
    print(f"TILE SIZE {TILE_SIZE} px WITH {WHITE_SPACE_SIZE} px LINES BETWEEN TILES")


def color_index(colors, c):
    for i in range(len(colors)):
        if equals(c, colors[i]):
            return i
    return -1


def get_cat_coords(screenshot, start_box, matrix, tile_step, n, colors):
    cats = []
    print("CATS FINDER")
    for i in range(n):
        for j in range(n):
            x, y = start_box[0] + j * tile_step, start_box[1] + i * tile_step
            c = screenshot.getpixel((x, y))
            ind = matrix[i][j]
            if not equals(c, colors[ind]):
                cats.append((i, j))
                print(i, j)
                print("cat color", c)
    return cats


def print_matrix(matrix, n):
    for i in range(n):
        for j in range(n):
            print(f"{matrix[i][j]:3d}", end=" ")
        print()
    print()


def print_cats(cats):
    print("CATS")
    for cat in cats:
        print(cat, end=" ")
    print()


def get_matrix(screenshot):
    px_step = 2
    y = FIRST_TILE_Y
    x = go_while_not_h(screenshot, COLOR_WHITE, WINDOW_LEFT, px_step, y)
    x_left = go_while_h(screenshot, COLOR_WHITE, x, px_step, y)
    y_left = go_while_not_v(screenshot, COLOR_WHITE, x_left, y, -px_step)
    print("TOP CORNER", x_left, y_left)
    diff = 5
    in_box = (x_left + diff, y_left + diff)

    get_tile_and_white_line_size(screenshot)
    global TILE_STEP
    TILE_STEP = TILE_SIZE + WHITE_SPACE_SIZE + 1

    n = get_number_of_cats(screenshot)

    colors = []
    count = 0
    matrix = [[0] * n for i in range(n)]

    for i in range(n):
        for j in range(n):
            x, y = in_box[0] + j * TILE_STEP, in_box[1] + i * TILE_STEP + 2
            # print(x, y)
            c = screenshot.getpixel((x, y))
            ind = color_index(colors, c)
            if ind == -1:
                colors.append(c)
                ind = count
                count += 1
                print(x, y)
                print(c)
            matrix[i][j] = ind

    half_tile_size = TILE_SIZE // 2
    global FIRST_CAT_TILE_CENTER
    FIRST_CAT_TILE_CENTER = (x_left + half_tile_size, y_left + half_tile_size)
    cats = get_cat_coords(screenshot, FIRST_CAT_TILE_CENTER, matrix, TILE_STEP, n, colors)

    print_matrix(matrix, n)
    print_cats(cats)

    return matrix, cats


def take_screenshot(name="screenshot3.png"):
    f = 1
    if f == 1:
        screenshot = pyautogui.screenshot()
        screenshot.save(name)
    else:
        screenshot = Image.open(name)
    return screenshot


def play_solution(answer):
    for i, j in answer:
        x, y = FIRST_CAT_TILE_CENTER[0] + j * TILE_STEP, FIRST_CAT_TILE_CENTER[1] + i * TILE_STEP
        pyautogui.click(x, y, 2, 0.05)
        time.sleep(0.1)
