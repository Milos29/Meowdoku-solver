import time

import pyautogui
from PIL.Image import Image
from util import print_matrix, print_cats

"""
        WINDOW_LEFT - x-coordinate of the first pixel that belongs to the Google Play Screen
       WINDOW_RIGHT - x-coordinate of the last pixel that belongs to the Google Play Screen
     WINDOW_HCENTER - x-coordinate of the middle of the Google Play Screen
   CATS_WHITE_SPACE - Number of pixels between cat symbols above
          CAT_WIDTH - Width of cat symbol above
   NEXT_LEVEL_COORD - Coordinate that belongs to next level button
   NEXT_LEVEL_COLOR - Color of the pixel at the above-mentioned coordinate 
        COLOR_WHITE - Rgb white color
           EPS_DIFF - Epsilon distance that decides if 2 colors are the same
          TILE_SIZE - Length of a tile in pixels
   WHITE_SPACE_SIZE - Length of white space between tiles in pixels
          TILE_STEP - Distance between two consecutive tiles (from top-left of one to 
                      top-left of another) in pixels
  FIRST_TILE_CENTER - Coordinates in pixels of the first tile
      CAT_COUNTER_Y - Y-coordinate in pixels of the place where cat symbols are
       FIRST_TILE_Y - Starting y-coordinate in pixels for finding top-left corner of the first tile
        IS_AD_COORD - Coordinate of pixel used to check if an ad is playing
        IS_AD_COLOR - Color of the pixel used to check if an ad is playing
          AD_COORDS - List of coordinates to click to skip an ad when its playing
     SKIP_LDB_COORD - Coordinate of a pixel pressed to skip leaderboard pop-up
SKIP_GLD_FISH_COORD - Coordinate of a pixel checked and press to skip golden fish level
SKIP_GLD_FISH_COLOR - Color of a pixel checked to skip golden fish level
"""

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
FIRST_TILE_CENTER = (0, 0)
CAT_COUNTER_Y = 220
FIRST_TILE_Y = 270
IS_AD_COORD = (1120, 982)
IS_AD_COLOR = (247, 242, 239)
AD_COORDS = [(720, 69), (728, 69), (1202, 73), (1208, 73)]
SKIP_LDB_COORD = (1182, 77)
SKIP_GLD_FISH_COORD = (862, 996)
SKIP_GLD_FISH_COLOR = (255, 252, 127)


def abs_diff(c1: tuple[int, ...], c2: tuple[int, ...]) -> int:
    """
    Returns Manhattan distance of 2 colors in rgb format.
    """
    return sum(abs(a - b) for a, b in zip(c1, c2))


def equals(c1: tuple[int, ...], c2: tuple[int, ...]) -> bool:
    """
    Returns if Manhattan distance of 2 colors is less or equal to defined epsilon value.
    """
    return abs_diff(c1, c2) <= EPS_DIFF


def go_while_not(screenshot: Image, color: tuple[int, ...], x_start: int, x_step: int,
                 y_start: int, y_step: int) -> tuple[int, int]:
    """
    Returns first pixel that doesn't have given color, while starting from _start field
    and going using given steps.
    """
    c = (-100, -100, -100)
    x_start -= x_step
    y_start -= y_step
    while not equals(color, c):
        x_start += x_step
        y_start += y_step
        c = screenshot.getpixel((x_start, y_start))
    return x_start, y_start


def go_while_not_h(screenshot: Image, color: tuple[int, ...], x_start: int,
                   x_step: int, y_start: int) -> int:
    """
    Returns x-coordinate of the first pixel that doesn't have given color, while starting from _start field
    and going horizontally.
    """
    return go_while_not(screenshot, color, x_start, x_step, y_start, 0)[0]


def go_while_not_v(screenshot: Image, color: tuple[int, ...], x_start: int,
                   y_start: int, y_step: int) -> int:
    """
    Returns y-coordinate of the first pixel that doesn't have given color, while starting from _start field
    and going vertically.
    """
    return go_while_not(screenshot, color, x_start, 0, y_start, y_step)[1]


def go_while(screenshot: Image, color: tuple[int, ...], x_start: int, x_step: int,
             y_start: int, y_step: int) -> tuple[int, int]:
    """
    Returns first pixel that has given color, while starting from _start field
    and going using given steps.
    """
    c = color
    x_start -= x_step
    y_start -= y_step
    while equals(color, c):
        x_start += x_step
        y_start += y_step
        c = screenshot.getpixel((x_start, y_start))
    return x_start, y_start


def go_while_h(screenshot: Image, color: tuple[int, ...], x_start: int, x_step: int, y_start: int) -> int:
    """
    Returns x-coordinate of the first pixel that has given color, while starting from _start field
    and going horizontally.
    """
    return go_while(screenshot, color, x_start, x_step, y_start, 0)[0]


def go_while_v(screenshot: Image, color: tuple[int, ...], x_start: int, y_start: int, y_step: int) -> int:
    """
    Returns y-coordinate of the first pixel that has given color, while starting from _start field
    and going vertically.
    """
    return go_while(screenshot, color, x_start, 0, y_start, y_step)[1]


def get_number_of_cats(screenshot: Image) -> int:
    """
    Returns detected number of cats.
    It's calculated as the length of the space for cat symbols divided by cat symbol length.
    """
    px_step = 2
    x_right = go_while_not_h(screenshot, COLOR_WHITE, WINDOW_RIGHT, -px_step, CAT_COUNTER_Y)
    x_left = go_while_not_h(screenshot, COLOR_WHITE, WINDOW_LEFT, px_step, CAT_COUNTER_Y)

    cats = (x_right - x_left - 2 * CATS_WHITE_SPACE) // CAT_WIDTH
    print("CAT COUNT", cats)
    return cats


def go_next_level() -> None:
    """
    Waits until it detects that the pop-up for next level has appeared and then presses it to go to next level.
    During the wait it also clicks some pixel so leaderboard that appears before it also disappears.
    """
    while True:
        time.sleep(0.5)
        pyautogui.click(SKIP_LDB_COORD)
        screenshot = pyautogui.screenshot()
        c = screenshot.getpixel(NEXT_LEVEL_COORD)
        # print(c)
        if equals(c, NEXT_LEVEL_COLOR):
            break
    time.sleep(0.5)
    screenshot = pyautogui.screenshot()
    g = screenshot.getpixel(SKIP_GLD_FISH_COORD)
    if equals(g, SKIP_GLD_FISH_COLOR):
        pyautogui.click(SKIP_GLD_FISH_COORD)
        print("Skipped Golden Fish")
    else:
        pyautogui.click(NEXT_LEVEL_COORD)
    time.sleep(1.5)


def skip_ads() -> None:
    """
    Detects that an ad is playing after going to next level and presses some
    pixels in top right and top left of the screen. It doesn't work for every
    ad as it doesn't detect places that should be clicked, but just clicks
    fixed ones. It can open ads instead of closing them.

    It's better if game is played while offline, so that ads don't
    waste time.
    """
    while True:
        screenshot = pyautogui.screenshot()
        c = screenshot.getpixel(IS_AD_COORD)
        if equals(c, IS_AD_COLOR):
            break
        for coord in AD_COORDS:
            pyautogui.click(coord)
        time.sleep(0.3)


def get_tile_and_white_line_size(screenshot: Image) -> None:
    """
    Sets the tile size and white space between them in pixels.
    """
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


def color_index(colors: list[tuple[int, ...]], c: tuple[int, ...]) -> int:
    """
    Returns index of the color or -1 if it's not in the list.
    """
    for i in range(len(colors)):
        if equals(c, colors[i]):
            return i
    return -1


def get_cat_coords(screenshot: Image, start_box: tuple[int, int], matrix: list[list[int]],
                   tile_step: int, n: int, colors: list[tuple[int, ...]]) -> list[tuple[int, int]]:
    """
    Returns list of coordinates of preplaced cats.
    """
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


def get_matrix(screenshot: Image) -> tuple[list[list[int]], list[tuple[int, int]]]:
    """
    Returns matrix and list of cats detected in the screenshot.
    """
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
    global FIRST_TILE_CENTER
    FIRST_TILE_CENTER = (x_left + half_tile_size, y_left + half_tile_size)
    cats = get_cat_coords(screenshot, FIRST_TILE_CENTER, matrix, TILE_STEP, n, colors)

    print_matrix(matrix, n)
    print_cats(cats)

    return matrix, cats


def take_screenshot(name: str = "screenshot.png", shouldSave: bool = False) -> Image:
    screenshot = pyautogui.screenshot()
    if shouldSave:
        screenshot.save(name)
    return screenshot


def play_solution(answer: list[tuple[int, int]]) -> None:
    """
    Clicks the fields in the given list of them.
    """
    for i, j in answer:
        x, y = FIRST_TILE_CENTER[0] + j * TILE_STEP, FIRST_TILE_CENTER[1] + i * TILE_STEP
        pyautogui.click(x, y, 2, 0.05)
        time.sleep(0.1)
