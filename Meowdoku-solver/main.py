import image


def main():
    s = image.take_screenshot()
    image.get_number_of_cats(s)
    image.get_tile_and_white_line_size(s)
    image.get_matrix(s)


if __name__ == "__main__":
    main()
