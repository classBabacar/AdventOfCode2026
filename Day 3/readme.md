## Approach

Part 1 is interesting. Start at any `#` and scan to the right. Whenever you find another `#` N cells away, drop down N rows from both of them and check
that those two cells are `#` too. If they are, that's a square.

Part 2 is more interesting, and I learned something cool: a tilted square is just a normal square whose side got rotated. When the "shift" happens, the row
and column distances swap places (and one of them flips sign). For example:

```
.#...
....#
.....
#....
...#.
```

- From the top `#`, the left corner is 3 rows down and 1 col left.
- The right corner is the flip side of that: 1 row down and 3 cols right.
- The really tricky one is the bottom corner. From the right `#`, just repeat
  the first step: (row + row_distance) and (col - col_distance).

## Complexity

With `n = rows × cols`:

|           | Complexity | Notes                                                               |
| --------- | ---------- | ------------------------------------------------------------------- |
| **Time**  | O(n²)      | each `#` (up to n) scans every cell below and to its left (up to n) |
| **Space** | O(n)       | the grid copy                                                       |
