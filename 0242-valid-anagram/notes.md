# 242. Valid Anagram

- Link: https://leetcode.com/problems/valid-anagram/
- Difficulty: Easy
- Pattern: Arrays & Hashing
- Solved: 2026-12-15

## Idea
- To check if two strings s and t are anagrams of each other. For this to happen, the letters and their respective frequencies across both strings must be the same.
- Can use a dictionary based approach?

## Complexity

- Time: O(m+n)
- Space: O(1)

## What tripped me up
- The looping and comparison across the strings tripped me up slightly, left the dictionary based approach and stuck with a sorting method soon enough.
- For the strings to be anagrams of each other, the first step is for them to be of the same length, can use an if case for this check, this was an easy initial guess.
- Storing in dictionaries was hard, since the positions might vary across both strings. Must resort to some other data structure to solve this issue?
- After searching online, ended up using the Sorted() function, which sorted the tokens in the strings and stored it in a list, making it easy for lookup and comparison.
- a simple equality operator check across both sorted lists gave up the true or false result intended.