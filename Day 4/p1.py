from input import input_lines


def main():

    barcode_cache = {}
    result_cache = {}

    instructions_required = 0
    for barcode in input_lines:
        if "?" in barcode:
            instructions_required += get_illegible_color_count(
                barcode_cache, result_cache, barcode
            )
        else:
            instructions_required += can_substring_fit(result_cache, barcode)

    print("Instructions Required:", instructions_required)


def get_illegible_color_count(barcode_cache, result_cache, barcode):
    barcode_combinations = get_bar_codes(barcode_cache, barcode)

    best = len(barcode)
    for barcode_combination in barcode_combinations:
        best = min(can_substring_fit(result_cache, barcode_combination), best)

    return best


def can_substring_fit(result_cache, barcode):

    if barcode in result_cache:
        return result_cache[barcode]

    shortest_length = len(barcode)

    for distance in range(1, len(barcode) + 1):
        sub_string = barcode[0:distance]
        idx, sub_string_length = 0, len(sub_string)

        while len(sub_string) != len(barcode):
            sub_string += sub_string[idx]
            idx += 1
            idx = idx % sub_string_length

        if sub_string == barcode and sub_string_length <= shortest_length:
            shortest_length = min(shortest_length, sub_string_length)

    result_cache[barcode] = shortest_length
    return result_cache[barcode]


def get_bar_codes(barcode_cache, barcode):

    if barcode in barcode_cache:
        return barcode_cache[barcode]

    all_barcodes = []

    def backtrack(idx, barcode, barcode_copy):
        if idx == len(barcode):
            all_barcodes.append("".join(barcode_copy))
            return

        if barcode[idx] == "?":
            for color in ["r", "o", "y", "g", "b", "v"]:
                barcode_copy.append(color)
                backtrack(idx + 1, barcode, barcode_copy)
                barcode_copy.pop()
        else:
            barcode_copy.append(barcode[idx])
            backtrack(idx + 1, barcode, barcode_copy)
            barcode_copy.pop()

    backtrack(0, barcode, [])

    barcode_cache[barcode] = all_barcodes
    return barcode_cache[barcode]


if __name__ == "__main__":
    main()
