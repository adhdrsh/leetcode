# 1. Two Sum

- Link: https://leetcode.com/problems/two-sum/
- Difficulty: Easy
- Pattern: Arrays & Hashing
- Solved: 2026-12-12

## Idea
- Iterate through the list one time and store the seen values in a dictionary with their positions. For every number in the list, find out how much is to be added to that number to make the sum of both equal to target. If the said value is already in the stored dictionary, return both positions. Or else, store current value and proceed with the next iteration

## Complexity

- Time: O(n)
- Space: O(n)

## What tripped me up

- I initially used a nested loop to check through all possible combinations, the O(n^2) solution was feasible in this case but as n grows, it is a bad solution.
- Left the Leetcode's class method without a return statement, which caused an indentation error.
- Using a dictionary helped by not having to lookup the positions again using a loop