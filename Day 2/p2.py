from input import input_lines
from collections import Counter


def main():

    # rybryb
    waypoints = ["r", "o", "y", "g", "b", "v"]

    r_precendece = ["r", "v", "b", "g", "y", "o"]
    o_precendece = ["o", "r", "v", "b", "g", "y"]
    y_precendece = ["y", "o", "r", "v", "b", "g"]
    g_precendece = ["g", "y", "o", "r", "v", "b"]
    b_precendece = ["b", "g", "y", "o", "r", "v"]
    v_precendece = ["v", "b", "g", "y", "o", "r"]

    n = len(waypoints)

    waypoint_count = Counter(input_lines[0].strip())

    idx, jump_count = 0, 0

    while waypoint_count:
        start = 6  # start from yourself and as you move away subtract 1
        if waypoints[idx] == "r":
            distance_to_jump = search_precedence(start, r_precendece, waypoint_count)

        elif waypoints[idx] == "o":
            distance_to_jump = search_precedence(start, o_precendece, waypoint_count)

        elif waypoints[idx] == "y":
            distance_to_jump = search_precedence(start, y_precendece, waypoint_count)

        elif waypoints[idx] == "g":
            distance_to_jump = search_precedence(start, g_precendece, waypoint_count)

        elif waypoints[idx] == "b":
            distance_to_jump = search_precedence(start, b_precendece, waypoint_count)

        elif waypoints[idx] == "v":
            distance_to_jump = search_precedence(start, v_precendece, waypoint_count)

        jump_count += distance_to_jump
        idx += distance_to_jump
        idx = idx % n  # prevent fall off

    print("Robot Travel Distance:", jump_count)


def search_precedence(start, precedence_array, waypoint_count):
    for precedence_waypoint in precedence_array:
        if precedence_waypoint in waypoint_count:
            waypoint_count[precedence_waypoint] -= 1

            if waypoint_count[precedence_waypoint] == 0:
                del waypoint_count[precedence_waypoint]
            break
        start -= 1
    return start


if __name__ == "__main__":
    main()
