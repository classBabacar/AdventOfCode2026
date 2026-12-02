from input import input_lines


def main():

    distances = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    waypoints = ["r", "o", "y", "g", "b", "v"]
    n = len(waypoints)

    program = input_lines[0].strip()

    robot_distance, idx = 0, 0

    for curr_waypoint in program:
        start = distances[waypoints[idx]]
        end = distances[curr_waypoint]

        # jumping to someone who is ahead of you is fine
        if start < end:
            robot_distance += end - start
            idx += end - start

        # jumping to yourself
        elif start == end:
            robot_distance += 6

        # jumping to someone behind you
        elif end < start:
            robot_distance += end + (n - start)
            idx += end + (n - start)

        # simulating jumps without falling off
        idx = idx % len(waypoints)

    print("Robot Travel Distance:", robot_distance)


if __name__ == "__main__":
    main()
