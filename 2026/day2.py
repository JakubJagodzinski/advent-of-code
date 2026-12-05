WAYPOINTS_INDEXES = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

WAYPOINTS_COUNT = len(WAYPOINTS_INDEXES)


def load_program():
    return open("inputs/day2.txt", "rt").read()


def count_program_distance(program):
    current_waypoint_index = 0
    total_distance = 0

    for waypoint in program:
        destination_waypoint_index = WAYPOINTS_INDEXES[waypoint]

        distance = count_distance(current_waypoint_index, destination_waypoint_index)
        total_distance += distance

        current_waypoint_index = (current_waypoint_index + distance) % WAYPOINTS_COUNT

    return total_distance


def count_distance(from_waypoint_index, to_waypoint_index):
    if from_waypoint_index < to_waypoint_index:
        return to_waypoint_index - from_waypoint_index
    else:
        return WAYPOINTS_COUNT - from_waypoint_index + to_waypoint_index


def rearrange_program(program):
    rearranged_program = ""

    waypoints_order = ['r', 'v', 'b', 'g', 'y', 'o']

    for waypoint in waypoints_order:
        rearranged_program += waypoint * program.count(waypoint)

    return rearranged_program


def main():
    base_program = load_program()

    print("PART ONE")
    print(count_program_distance(base_program))

    print("PART TWO")
    rearranged_program = rearrange_program(base_program)
    print(count_program_distance(rearranged_program))


if __name__ == '__main__':
    main()
