def init_counters_map():
    file = open("inputs/day1.txt", "rt")

    counters_map = {}

    for line in file.readlines():
        line = line.strip()
        counters_map[line] = 1 if line not in counters_map else counters_map[line] + 1

    return counters_map


def count_product(sorted_counters_map):
    return int(sorted_counters_map[0][0]) * int(sorted_counters_map[1][0]) * int(sorted_counters_map[2][0])


def main():
    counters_map = init_counters_map()
    sorted_counters_map = sorted(counters_map.items(), key=lambda value: value[1], reverse=True)

    print("PART ONE")
    print(count_product(sorted_counters_map))

    print("PART TWO")
    sorted_counters_map.reverse()
    print(count_product(sorted_counters_map))


if __name__ == '__main__':
    main()
