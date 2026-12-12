# 217. Contains Duplicate

- Link: https://leetcode.com/problems/contains-duplicate/
- Difficulty: Easy
- Pattern: Arrays & Hashing
- Solved: 2026-12-12

## Idea
- To find if there are any duplicate elements in a given array and return true or false
- Storing the values from the given array into a set and checking if the new element is already in the set, returns true if yes, or adds the current element to the set if not, until the array is exhausted.
## Complexity

- Time: O(n)
- Space: O(n)

## What tripped me up
- the concept was easy to implement.
- I found out one alternative method:
Create a set with the given elements, compare length of array and set. If set length<array length, there are duplicates, otherwise, no.

