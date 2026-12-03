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

    square_count = 0

    square_count += check_down_left(grid, row, col, cols, rows)
    square_count += check_right(grid, row, col, cols, rows)

    return square_count


def check_down_left(grid, row, col, cols, rows):

    squares_count = 0
    for new_col in range(col - 1, -1, -1):
        for new_row in range(row + 1, rows):
            if grid[new_row][new_col] == "#":
                col_movements = col - new_col
                row_movements = new_row - row

                if check_right_shift(
                    grid, row + col_movements, col + row_movements, cols, rows
                ):
                    diagnoal_row = row + col_movements
                    diagnoal_col = col + row_movements

                    if check_diagnoal_shift(
                        grid,
                        diagnoal_row + row_movements,
                        diagnoal_col - col_movements,
                        cols,
                        rows,
                    ):
                        squares_count += 1

    return squares_count


def check_right_shift(grid, row, col, cols, rows):

    if row >= rows or col >= cols:
        return False

    if grid[row][col] == "#":
        return True

    return False


def check_diagnoal_shift(grid, row, col, cols, rows):

    if row >= rows or col >= cols:
        return False

    if col < 0 or row < 0:
        return False

    if grid[row][col] == "#":
        return True

    return False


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
