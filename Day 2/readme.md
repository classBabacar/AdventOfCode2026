## Approach

Part 1 is a straightforward simulation, the program fixes every move, so I just track the robot's current color and sum the hop distances, using modulo 6 to avoid building the strip. Part 2 is where a greedy approach comes in, since I can rearrange the instructions, at each step I pick the remaining color that gives the longest hop from my current position. Since that choice only depends on the current color and the remaining counts, a Counter plus a "farthest hop first" rule is enough.

Greedy description: At any given moment, what is the best logical choice I can make. What makes this problem interesting is its harder to come up with a counter example, so I basically wrote this program with more hope than logic. :(

## Complexity

|           | Complexity              | Notes                                                                                      |
| --------- | ----------------------- | ------------------------------------------------------------------------------------------ |
| **Time**  | O(n) - len of `Counter` | should run N times and at most 6 checks for those N times, each instruction only used once |
| **Space** | O(1)                    | at most there will always be 6 distinct elements in `Counter`                              |
