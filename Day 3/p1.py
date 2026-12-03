from input import input_lines


def main():

    grid = create_grid(input_lines)
    square_count = process_grid(grid)
    print("Squares Found:", square_count)


def create_grid(input_lines):

    grid = []
    for row in input_lines:
        grid_row = []
        for col in row:
            grid_row.append(col)

        grid.append(grid_row)

    return grid


def process_grid(grid):

    rows = len(grid)
    cols = len(grid[0])

    result = 0
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == "#":
                result += squares_found(grid, row, col, cols, rows)

    return result


def squares_found(grid, row, col, cols, rows):

    return check_right(grid, row, col, cols, rows)


def check_right(grid, row, col, cols, rows):

    distance, squares_count = 0, 0

    for new_col in range(col + 1, cols):
        distance += 1
        if grid[row][new_col] == "#":
            if check_down(grid, row + distance, col, rows) and check_diagnoal(
                grid, row + distance, col + distance, cols, rows
            ):
                squares_count += 1

    return squares_count


def check_diagnoal(grid, row, col, cols, rows):

    if row >= rows or col >= cols:
        return False

    if grid[row][col] == "#":
        return True

    return False


def check_down(grid, row, col, rows):

    if row >= rows:
        return False

    if grid[row][col] == "#":
        return True

    return False


if __name__ == "__main__":
    main()
