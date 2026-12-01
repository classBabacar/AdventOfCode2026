## Approach

Pretty self explanatory problem, all you need is a hashmap, and go through it normally or reverse with some index (after sorting). In my case, I used a heap, which will do all of the sorting mechanism for me and by default python is a minheap and to get a max you can multiply the heap key by -1.

## Complexity

|           | Complexity     | Notes                                                                      |
| --------- | -------------- | -------------------------------------------------------------------------- |
| **Time**  | O(n + k log n) | where k is 3 or whatever amount of elements we are looking from the top    |
| **Space** | O(n)           | distinct elements in the input lines since we directly move into `Counter` |
