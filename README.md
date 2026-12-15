# LeetCode

My LeetCode solutions in Python, one folder per problem. Each has the solution and a short `notes.md` on the idea, the time and space complexity, and what I got wrong first. The notes are what I revise from.

Problem statements belong to LeetCode, so each entry links to the problem instead of copying it.

## Progress

<!-- table:start -->
**3 solved**: 3 easy, 0 medium, 0 hard

| # | Problem | Difficulty | Pattern | Files |
|---|---|---|---|---|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Arrays & Hashing | [solution](0001-two-sum/solution.py) · [notes](0001-two-sum/notes.md) |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Arrays & Hashing | [solution](0217-contains-duplicate/solution.py) · [notes](0217-contains-duplicate/notes.md) |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | Arrays & Hashing | [solution](0242-valid-anagram/solution.py) · [notes](0242-valid-anagram/notes.md) |
<!-- table:end -->

## Adding a problem

```bash
python3 lc.py 49 group-anagrams medium "Arrays & Hashing"
```

This makes `0049-group-anagrams/` with a `solution.py` and a `notes.md` to fill in, and adds the problem to the table above. The slug is the part of the problem's URL after `/problems/`. Once it's solved and the notes are written, the script prints the commit command to run. `python3 lc.py --readme` rebuilds the table after editing notes by hand.
