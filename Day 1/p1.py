from input import input_lines
from collections import Counter
import heapq


def main():

    heap = []
    map = Counter(input_lines)

    for key, value in map.items():
        heapq.heappush(heap, (-value, int(key)))

    result = 1
    k = 3  # how many elements we are looking
    while k > 0:
        _, top_value = heapq.heappop(heap)
        result = result * top_value
        k = k - 1

    print("Answer: ", result)


if __name__ == "__main__":
    main()
