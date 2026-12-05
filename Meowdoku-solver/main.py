import image
import solver
import time
import keyboard
import multiprocessing

MODE = 1


def f():
    if MODE == 1:
        while True:
            s = image.take_screenshot()
            image.get_number_of_cats(s)
            image.get_tile_and_white_line_size(s)
            matrix, cats = image.get_matrix(s)
            answer = solver.solve(matrix, cats)

            if answer is None:
                print("Couldn't find a solution.")
                break

            image.play_solution(answer)
            time.sleep(1)
            image.go_next_level()
            time.sleep(1)
            image.skip_ads()
            time.sleep(4.5)

    else:
        s = image.take_screenshot("slika.png")
        print(s.getpixel((1120, 982)))


def main():
    process = multiprocessing.Process(target=f)
    process.start()

    keyboard.wait('esc')

    print("ESC pressed. Stopping...")
    process.terminate()
    process.join()


if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()
