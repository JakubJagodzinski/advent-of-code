def read_forest_map():
    forest_map = open("inputs/day3.txt", "rt").readlines()
    forest_map = [row.strip() for row in forest_map]
    return forest_map


def main():
    forest_map = read_forest_map()

    map_side_length = len(forest_map)

    normal_squares = 0

    for row_nr in range(map_side_length):
        for col_nr in range(map_side_length):
            if forest_map[row_nr][col_nr] == '#':
                max_side_length = min(map_side_length - row_nr, map_side_length - col_nr)
                for side_length in range(1, max_side_length):
                    conditions = [
                        forest_map[row_nr][col_nr + side_length] == '#',
                        forest_map[row_nr + side_length][col_nr] == '#',
                        forest_map[row_nr + side_length][col_nr + side_length] == '#'
                    ]

                    if all(conditions):
                        normal_squares += 1

    print("PART ONE")
    print(normal_squares)

    rotated_squares = 0

    for side_length in range(2, map_side_length + 1):
        for row_nr in range(map_side_length - side_length + 1):
            for col_nr in range(map_side_length - side_length + 1):
                for x_offset in range(1, side_length - 1):
                    if forest_map[row_nr][col_nr + x_offset] == '#':
                        space_before = x_offset
                        space_after = side_length - space_before - 1

                        conditions = [
                            forest_map[row_nr + space_before][col_nr + side_length - 1] == '#',
                            forest_map[row_nr + side_length - 1][col_nr + side_length - 1 - x_offset] == '#',
                            forest_map[row_nr + space_after][col_nr] == '#'
                        ]

                        if all(conditions):
                            rotated_squares += 1

    print("PART TWO")
    print(f"rotated squares: {rotated_squares}")
    print(normal_squares + rotated_squares)


if __name__ == '__main__':
    main()
