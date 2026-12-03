import pyautogui
from PIL import Image

WINDOW_LEFT = 686
WINDOW_RIGHT = 1229
WINDOW_HCENTER = (WINDOW_RIGHT + WINDOW_LEFT) // 2
CATS_WHITE_SPACE = 10
CAT_WIDTH = 33
NEXT_LEVEL_COORD = (WINDOW_HCENTER, 840)
NEXT_LEVEL_COLOR = (241, 147, 32)
COLOR_WHITE = (255, 255, 255)
EPS_DIFF = 20


def abs_diff(c1, c2):
    return sum(abs(a - b) for a, b in zip(c1, c2))


def go_while_not(screenshot, color, x_start, x_step, y_start, y_step):
    c = (-100, -100, -100)
    x_start -= x_step
    y_start -= y_step
    while abs_diff(color, c) > EPS_DIFF:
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
    while abs_diff(color, c) <= EPS_DIFF:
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
    x_right = go_while_not_h(screenshot, COLOR_WHITE, WINDOW_RIGHT, -px_step, 270)
    x_left = go_while_not_h(screenshot, COLOR_WHITE, WINDOW_LEFT, px_step, 270)

    cats = (x_right - x_left - 2 * CATS_WHITE_SPACE) // CAT_WIDTH
    print("CAT COUNT", cats)
    return cats


def go_next_level():
    pyautogui.click(NEXT_LEVEL_COORD)


def get_tile_and_white_line_size(screenshot):
    px_step = 2
    y = 350

    x = go_while_not_h(screenshot, COLOR_WHITE, WINDOW_LEFT, px_step, y)
    x_left = go_while_h(screenshot, COLOR_WHITE, x, px_step, y)
    x_right = go_while_not_h(screenshot, COLOR_WHITE, x_left, px_step, y)
    x_white_left = go_while_not_h(screenshot, COLOR_WHITE, x_right - px_step, 1, y)
    x_white_right = go_while_h(screenshot, COLOR_WHITE, x_white_left, 1, y)

    white_space_size = x_white_right - x_white_left
    size = x_right - x_left
    print(f"TILE SIZE {size} px WITH {white_space_size} px LINES BETWEEN TILES")
    return size, white_space_size


def color_index(colors, c):
    for i in range(len(colors)):
        if abs_diff(colors[i], c) <= EPS_DIFF:
            return i
    return -1


def get_matrix(screenshot):
    px_step = 2
    y = 350
    x = go_while_not_h(screenshot, COLOR_WHITE, WINDOW_LEFT, px_step, y)
    x_left = go_while_h(screenshot, COLOR_WHITE, x, px_step, y)
    y_left = go_while_not_v(screenshot, COLOR_WHITE, x_left, y, -px_step)
    diff = 5
    in_box = (x_left + diff, y_left + diff)

    tile_size, white_space_size = get_tile_and_white_line_size(screenshot)
    tile_step = tile_size + white_space_size

    n = get_number_of_cats(screenshot)

    colors = []
    count = 0
    matrix = [[0] * n for i in range(n)]

    for i in range(n):
        for j in range(n):
            x, y = in_box[0] + j * tile_step, in_box[1] + i * tile_step
            print(x, y)
            c = screenshot.getpixel((x, y))
            ind = color_index(colors, c)
            if ind == -1:
                colors.append(c)
                ind = count
                count += 1
                print(c)
            matrix[i][j] = ind

    for i in range(n):
        for j in range(n):
            print(matrix[i][j], end=" ")
        print()


def take_screenshot(name="screenshot2.png"):
    f = 10
    if f == 1:
        screenshot = pyautogui.screenshot()
        screenshot.save(name)
    else:
        screenshot = Image.open(name)
    return screenshot

