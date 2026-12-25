# 150 Easy LeetCode Questions, Explained With Pictures

150 very basic questions, from "add two numbers" to your first dynamic programming problem. Every question has:

- the question in simple words
- the idea behind the solution
- a picture that shows the code running, **step by step**
- a short Python solution with tests you can run
- how fast it is, and the mistake most beginners make

## How to use it

1. Start at number 1 and go in order. Later questions use tricks from earlier ones.
2. Read the question and try it on LeetCode for 15 minutes. It is fine if you do not finish.
3. Look at the picture. Then write the code yourself, without copying.
4. Come back after a few days and solve it again.

To run a solution, open its folder and type `python3 solution.py`.

## How to read the pictures

![Example: Running Sum of 1d Array](02-lists/023-running-sum-of-1d-array/steps.svg)

| Color | Meaning |
|---|---|
| Blue | The code is looking at this right now |
| Green | Done, kept, or part of the answer |
| Red | A problem, or something that gets removed |
| Dashed grey | Already passed or skipped |

The small blue arrows show where a variable like `i` or `left` points.

## What does O(n) mean?

It tells you how the work grows when the input gets bigger. `n` is the size of the input.

| Name | In simple words | Steps for 1,000 items |
|---|---|---|
| O(1) | Always the same work | 1 |
| O(log n) | Half goes away in each step | about 10 |
| O(n) | Look at each item once | 1,000 |
| O(n log n) | Sorting | about 10,000 |
| O(n²) | A loop inside a loop | 1,000,000 |

## All questions

| Part | Topic | Questions |
|---|---|---|
| 1 | [First Steps: Numbers](#1-first-steps-numbers) | 1–20 |
| 2 | [Lists](#2-lists) | 21–47 |
| 3 | [Grids](#3-grids) | 48–53 |
| 4 | [Strings](#4-strings) | 54–73 |
| 5 | [Dictionaries and Sets](#5-dictionaries-and-sets) | 74–91 |
| 6 | [Two Pointers](#6-two-pointers) | 92–102 |
| 7 | [Sliding Window, Sorting and Greedy](#7-sliding-window-sorting-and-greedy) | 103–109 |
| 8 | [Binary Search](#8-binary-search) | 110–114 |
| 9 | [Stacks](#9-stacks) | 115–122 |
| 10 | [Linked Lists](#10-linked-lists) | 123–129 |
| 11 | [Trees](#11-trees) | 130–140 |
| 12 | [Bits](#12-bits) | 141–146 |
| 13 | [Dynamic Programming](#13-dynamic-programming) | 147–150 |

### 1. First Steps: Numbers

Variables, `if`, loops, and the famous `% 10` trick.

| # | Question | The trick | LeetCode |
|---:|---|---|---:|
| 1 | [Add Two Integers](01-first-steps/001-add-two-integers/) | Use the + operator | [2235](https://leetcode.com/problems/add-two-integers) |
| 2 | [Convert the Temperature](01-first-steps/002-convert-the-temperature/) | Put the number into two formulas | [2469](https://leetcode.com/problems/convert-the-temperature) |
| 3 | [Smallest Even Multiple](01-first-steps/003-smallest-even-multiple/) | Even already? Keep it. Odd? Double it | [2413](https://leetcode.com/problems/smallest-even-multiple) |
| 4 | [Find the Maximum Achievable Number](01-first-steps/004-find-the-maximum-achievable-number/) | Both numbers move, so each step is worth 2 | [2769](https://leetcode.com/problems/find-the-maximum-achievable-number) |
| 5 | [Calculate Delayed Arrival Time](01-first-steps/005-calculate-delayed-arrival-time/) | Use % 24 so the clock wraps around | [2651](https://leetcode.com/problems/calculate-delayed-arrival-time) |
| 6 | [Fizz Buzz](01-first-steps/006-fizz-buzz/) | Check "divisible by both" first | [412](https://leetcode.com/problems/fizz-buzz) |
| 7 | [Subtract the Product and Sum of Digits of an Integer](01-first-steps/007-subtract-the-product-and-sum-of-digits-of-an-integer/) | % 10 takes the last digit, // 10 removes it | [1281](https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer) |
| 8 | [Number of Steps to Reduce a Number to Zero](01-first-steps/008-number-of-steps-to-reduce-a-number-to-zero/) | Follow the rules and count | [1342](https://leetcode.com/problems/number-of-steps-to-reduce-a-number-to-zero) |
| 9 | [Count the Digits That Divide a Number](01-first-steps/009-count-the-digits-that-divide-a-number/) | Take digits with % 10 and test each one | [2520](https://leetcode.com/problems/count-the-digits-that-divide-a-number) |
| 10 | [Count Odd Numbers in an Interval Range](01-first-steps/010-count-odd-numbers-in-an-interval-range/) | Count odds up to high, minus odds below low | [1523](https://leetcode.com/problems/count-odd-numbers-in-an-interval-range) |
| 11 | [Number of Common Factors](01-first-steps/011-number-of-common-factors/) | Try every number up to the smaller one | [2427](https://leetcode.com/problems/number-of-common-factors) |
| 12 | [Sign of the Product of an Array](01-first-steps/012-sign-of-the-product-of-an-array/) | Only count the minus signs | [1822](https://leetcode.com/problems/sign-of-the-product-of-an-array) |
| 13 | [Harshad Number](01-first-steps/013-harshad-number/) | Add the digits, then test with % | [3099](https://leetcode.com/problems/harshad-number) |
| 14 | [A Number After a Double Reversal](01-first-steps/014-a-number-after-a-double-reversal/) | Only a zero at the end gets lost | [2119](https://leetcode.com/problems/a-number-after-a-double-reversal) |
| 15 | [Palindrome Number](01-first-steps/015-palindrome-number/) | Build the reversed number and compare | [9](https://leetcode.com/problems/palindrome-number) |
| 16 | [Count of Matches in Tournament](01-first-steps/016-count-of-matches-in-tournament/) | Each match knocks out one team | [1688](https://leetcode.com/problems/count-of-matches-in-tournament) |
| 17 | [Pass the Pillow](01-first-steps/017-pass-the-pillow/) | Walk, and turn around at both ends | [2582](https://leetcode.com/problems/pass-the-pillow) |
| 18 | [Three Divisors](01-first-steps/018-three-divisors/) | Count how many numbers divide n | [1952](https://leetcode.com/problems/three-divisors) |
| 19 | [Water Bottles](01-first-steps/019-water-bottles/) | Drink, swap empties, repeat | [1518](https://leetcode.com/problems/water-bottles) |
| 20 | [Calculate Money in Leetcode Bank](01-first-steps/020-calculate-money-in-leetcode-bank/) | Monday goes up by 1 every week | [1716](https://leetcode.com/problems/calculate-money-in-leetcode-bank) |

### 2. Lists

Walk through a list, count things, keep a running total, remember the best so far.

| # | Question | The trick | LeetCode |
|---:|---|---|---:|
| 21 | [Concatenation of Array](02-lists/021-concatenation-of-array/) | Walk through the list twice | [1929](https://leetcode.com/problems/concatenation-of-array) |
| 22 | [Build Array from Permutation](02-lists/022-build-array-from-permutation/) | Use a value as an index | [1920](https://leetcode.com/problems/build-array-from-permutation) |
| 23 | [Running Sum of 1d Array](02-lists/023-running-sum-of-1d-array/) | Keep one running total | [1480](https://leetcode.com/problems/running-sum-of-1d-array) |
| 24 | [Richest Customer Wealth](02-lists/024-richest-customer-wealth/) | Sum each row, remember the best | [1672](https://leetcode.com/problems/richest-customer-wealth) |
| 25 | [Kids With the Greatest Number of Candies](02-lists/025-kids-with-the-greatest-number-of-candies/) | Find the biggest number first | [1431](https://leetcode.com/problems/kids-with-the-greatest-number-of-candies) |
| 26 | [Shuffle the Array](02-lists/026-shuffle-the-array/) | Two halves, one index | [1470](https://leetcode.com/problems/shuffle-the-array) |
| 27 | [Final Value of Variable After Performing Operations](02-lists/027-final-value-of-variable-after-performing-operations/) | A + means add one, a - means take one | [2011](https://leetcode.com/problems/final-value-of-variable-after-performing-operations) |
| 28 | [Number of Good Pairs](02-lists/028-number-of-good-pairs/) | Count how many equal numbers came before | [1512](https://leetcode.com/problems/number-of-good-pairs) |
| 29 | [How Many Numbers Are Smaller Than the Current Number](02-lists/029-how-many-numbers-are-smaller-than-the-current-number/) | Sort first, then the place tells you the answer | [1365](https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number) |
| 30 | [Create Target Array in the Given Order](02-lists/030-create-target-array-in-the-given-order/) | list.insert(place, value) | [1389](https://leetcode.com/problems/create-target-array-in-the-given-order) |
| 31 | [Find Numbers with Even Number of Digits](02-lists/031-find-numbers-with-even-number-of-digits/) | Turn the number into text to count digits | [1295](https://leetcode.com/problems/find-numbers-with-even-number-of-digits) |
| 32 | [Number of Employees Who Met the Target](02-lists/032-number-of-employees-who-met-the-target/) | Loop and count with one if | [2798](https://leetcode.com/problems/number-of-employees-who-met-the-target) |
| 33 | [Find Minimum Operations to Make All Elements Divisible by Three](02-lists/033-find-minimum-operations-to-make-all-elements-divisible-by-three/) | Not divisible by 3? It needs exactly 1 step | [3190](https://leetcode.com/problems/find-minimum-operations-to-make-all-elements-divisible-by-three) |
| 34 | [Find Words Containing Character](02-lists/034-find-words-containing-character/) | Python's "in" checks for a letter | [2942](https://leetcode.com/problems/find-words-containing-character) |
| 35 | [Find the Highest Altitude](02-lists/035-find-the-highest-altitude/) | Running total + best so far | [1732](https://leetcode.com/problems/find-the-highest-altitude) |
| 36 | [Max Consecutive Ones](02-lists/036-max-consecutive-ones/) | Count ones, reset at every zero | [485](https://leetcode.com/problems/max-consecutive-ones) |
| 37 | [Three Consecutive Odds](02-lists/037-three-consecutive-odds/) | Count odds, reset at every even | [1550](https://leetcode.com/problems/three-consecutive-odds) |
| 38 | [Maximum Product of Two Elements in an Array](02-lists/038-maximum-product-of-two-elements-in-an-array/) | Find the two biggest numbers | [1464](https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array) |
| 39 | [Find Greatest Common Divisor of Array](02-lists/039-find-greatest-common-divisor-of-array/) | Repeat: replace (a, b) with (b, a % b) | [1979](https://leetcode.com/problems/find-greatest-common-divisor-of-array) |
| 40 | [Maximum Sum With Exactly K Elements](02-lists/040-maximum-sum-with-exactly-k-elements/) | Always pick the biggest | [2656](https://leetcode.com/problems/maximum-sum-with-exactly-k-elements) |
| 41 | [Find Pivot Index](02-lists/041-find-pivot-index/) | Right side = total − left side − me | [724](https://leetcode.com/problems/find-pivot-index) |
| 42 | [Largest Number At Least Twice of Others](02-lists/042-largest-number-at-least-twice-of-others/) | Compare the biggest with the second biggest | [747](https://leetcode.com/problems/largest-number-at-least-twice-of-others) |
| 43 | [Plus One](02-lists/043-plus-one/) | Walk from the end; a 9 becomes 0 and carries | [66](https://leetcode.com/problems/plus-one) |
| 44 | [Monotonic Array](02-lists/044-monotonic-array/) | Cross out "going up" or "going down" | [896](https://leetcode.com/problems/monotonic-array) |
| 45 | [Transform Array by Parity](02-lists/045-transform-array-by-parity/) | Count the evens, then write 0s and 1s | [3467](https://leetcode.com/problems/transform-array-by-parity) |
| 46 | [Number of Students Doing Homework at a Given Time](02-lists/046-number-of-students-doing-homework-at-a-given-time/) | Check start <= time <= end | [1450](https://leetcode.com/problems/number-of-students-doing-homework-at-a-given-time) |
| 47 | [Count Pairs Whose Sum is Less than Target](02-lists/047-count-pairs-whose-sum-is-less-than-target/) | Two loops check every pair | [2824](https://leetcode.com/problems/count-pairs-whose-sum-is-less-than-target) |

### 3. Grids

A grid is a list of lists. You walk through rows and columns.

| # | Question | The trick | LeetCode |
|---:|---|---|---:|
| 48 | [Matrix Diagonal Sum](03-grids/048-matrix-diagonal-sum/) | Row i: take column i and column n−1−i | [1572](https://leetcode.com/problems/matrix-diagonal-sum) |
| 49 | [Transpose Matrix](03-grids/049-transpose-matrix/) | Columns become rows | [867](https://leetcode.com/problems/transpose-matrix) |
| 50 | [Flipping an Image](03-grids/050-flipping-an-image/) | Reverse each row, then swap 0 and 1 | [832](https://leetcode.com/problems/flipping-an-image) |
| 51 | [Count Negative Numbers in a Sorted Matrix](03-grids/051-count-negative-numbers-in-a-sorted-matrix/) | Start in a corner and take a staircase walk | [1351](https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix) |
| 52 | [Toeplitz Matrix](03-grids/052-toeplitz-matrix/) | Compare each cell with its upper-left neighbour | [766](https://leetcode.com/problems/toeplitz-matrix) |
| 53 | [Island Perimeter](03-grids/053-island-perimeter/) | 4 sides per land, minus 2 for each touching pair | [463](https://leetcode.com/problems/island-perimeter) |

### 4. Strings

Text is a row of letters. You read it one letter at a time.

| # | Question | The trick | LeetCode |
|---:|---|---|---:|
| 54 | [Defanging an IP Address](04-strings/054-defanging-an-ip-address/) | Build a new string piece by piece | [1108](https://leetcode.com/problems/defanging-an-ip-address) |
| 55 | [To Lower Case](04-strings/055-to-lower-case/) | Capital + 32 = small letter | [709](https://leetcode.com/problems/to-lower-case) |
| 56 | [Jewels and Stones](04-strings/056-jewels-and-stones/) | Put the jewels in a set | [771](https://leetcode.com/problems/jewels-and-stones) |
| 57 | [Goal Parser Interpretation](04-strings/057-goal-parser-interpretation/) | Look at the next letter to decide | [1678](https://leetcode.com/problems/goal-parser-interpretation) |
| 58 | [Maximum Number of Words Found in Sentences](04-strings/058-maximum-number-of-words-found-in-sentences/) | Words = spaces + 1 | [2114](https://leetcode.com/problems/maximum-number-of-words-found-in-sentences) |
| 59 | [Split a String in Balanced Strings](04-strings/059-split-a-string-in-balanced-strings/) | +1 for L, −1 for R, cut at zero | [1221](https://leetcode.com/problems/split-a-string-in-balanced-strings) |
| 60 | [Score of a String](04-strings/060-score-of-a-string/) | Compare neighbours with ord() | [3110](https://leetcode.com/problems/score-of-a-string) |
| 61 | [Determine if String Halves Are Alike](04-strings/061-determine-if-string-halves-are-alike/) | +1 for vowels in the left half, −1 in the right | [1704](https://leetcode.com/problems/determine-if-string-halves-are-alike) |
| 62 | [Merge Strings Alternately](04-strings/062-merge-strings-alternately/) | Take one letter from each, in turn | [1768](https://leetcode.com/problems/merge-strings-alternately) |
| 63 | [Length of Last Word](04-strings/063-length-of-last-word/) | Walk from the end: skip spaces, then count | [58](https://leetcode.com/problems/length-of-last-word) |
| 64 | [Longest Common Prefix](04-strings/064-longest-common-prefix/) | Shorten the guess until it fits | [14](https://leetcode.com/problems/longest-common-prefix) |
| 65 | [Find the Index of the First Occurrence in a String](04-strings/065-find-the-index-of-the-first-occurrence-in-a-string/) | Try every starting place | [28](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string) |
| 66 | [Replace All Digits with Characters](04-strings/066-replace-all-digits-with-characters/) | Letter + number = later letter | [1844](https://leetcode.com/problems/replace-all-digits-with-characters) |
| 67 | [Reverse Prefix of Word](04-strings/067-reverse-prefix-of-word/) | Find the letter, flip the first part | [2000](https://leetcode.com/problems/reverse-prefix-of-word) |
| 68 | [Reverse Words in a String III](04-strings/068-reverse-words-in-a-string-iii/) | Split, flip each word, join | [557](https://leetcode.com/problems/reverse-words-in-a-string-iii) |
| 69 | [Detect Capital](04-strings/069-detect-capital/) | Count capitals, then check three cases | [520](https://leetcode.com/problems/detect-capital) |
| 70 | [Robot Return to Origin](04-strings/070-robot-return-to-origin/) | x for left and right, y for up and down | [657](https://leetcode.com/problems/robot-return-to-origin) |
| 71 | [Consecutive Characters](04-strings/071-consecutive-characters/) | Same as before? Count up. Different? Back to 1 | [1446](https://leetcode.com/problems/consecutive-characters) |
| 72 | [Roman to Integer](04-strings/072-roman-to-integer/) | Small before big means subtract | [13](https://leetcode.com/problems/roman-to-integer) |
| 73 | [Remove Trailing Zeros From a String](04-strings/073-remove-trailing-zeros-from-a-string/) | Walk back from the end while you see 0 | [2710](https://leetcode.com/problems/remove-trailing-zeros-from-a-string) |

### 5. Dictionaries and Sets

The most useful tools of all: remember what you have already seen.

| # | Question | The trick | LeetCode |
|---:|---|---|---:|
| 74 | [Contains Duplicate](05-dictionaries-and-sets/074-contains-duplicate/) | A set remembers what you have seen | [217](https://leetcode.com/problems/contains-duplicate) |
| 75 | [Two Sum](05-dictionaries-and-sets/075-two-sum/) | Look for the missing part in a dictionary | [1](https://leetcode.com/problems/two-sum) |
| 76 | [Valid Anagram](05-dictionaries-and-sets/076-valid-anagram/) | Count up for s, count down for t | [242](https://leetcode.com/problems/valid-anagram) |
| 77 | [Ransom Note](05-dictionaries-and-sets/077-ransom-note/) | Count what you have, then use it up | [383](https://leetcode.com/problems/ransom-note) |
| 78 | [First Unique Character in a String](05-dictionaries-and-sets/078-first-unique-character-in-a-string/) | First count, then look again | [387](https://leetcode.com/problems/first-unique-character-in-a-string) |
| 79 | [Find the Difference](05-dictionaries-and-sets/079-find-the-difference/) | Take letters away; the one you cannot take is new | [389](https://leetcode.com/problems/find-the-difference) |
| 80 | [Intersection of Two Arrays](05-dictionaries-and-sets/080-intersection-of-two-arrays/) | Two sets: one to check, one for the answer | [349](https://leetcode.com/problems/intersection-of-two-arrays) |
| 81 | [Majority Element](05-dictionaries-and-sets/081-majority-element/) | Voting: same +1, different −1 | [169](https://leetcode.com/problems/majority-element) |
| 82 | [Unique Number of Occurrences](05-dictionaries-and-sets/082-unique-number-of-occurrences/) | Count, then check the counts for duplicates | [1207](https://leetcode.com/problems/unique-number-of-occurrences) |
| 83 | [Check if the Sentence Is Pangram](05-dictionaries-and-sets/083-check-if-the-sentence-is-pangram/) | A set of letters must have size 26 | [1832](https://leetcode.com/problems/check-if-the-sentence-is-pangram) |
| 84 | [Sum of Unique Elements](05-dictionaries-and-sets/084-sum-of-unique-elements/) | Count, then add the numbers with count 1 | [1748](https://leetcode.com/problems/sum-of-unique-elements) |
| 85 | [Isomorphic Strings](05-dictionaries-and-sets/085-isomorphic-strings/) | Two dictionaries, one for each direction | [205](https://leetcode.com/problems/isomorphic-strings) |
| 86 | [Missing Number](05-dictionaries-and-sets/086-missing-number/) | Expected sum − real sum | [268](https://leetcode.com/problems/missing-number) |
| 87 | [Find All Numbers Disappeared in an Array](05-dictionaries-and-sets/087-find-all-numbers-disappeared-in-an-array/) | Put it in a set, then check 1 to n | [448](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array) |
| 88 | [Contains Duplicate II](05-dictionaries-and-sets/088-contains-duplicate-ii/) | Remember the last index of each number | [219](https://leetcode.com/problems/contains-duplicate-ii) |
| 89 | [Longest Palindrome](05-dictionaries-and-sets/089-longest-palindrome/) | Use pairs, plus one letter for the middle | [409](https://leetcode.com/problems/longest-palindrome) |
| 90 | [First Letter to Appear Twice](05-dictionaries-and-sets/090-first-letter-to-appear-twice/) | The first letter already in the set wins | [2351](https://leetcode.com/problems/first-letter-to-appear-twice) |
| 91 | [Destination City](05-dictionaries-and-sets/091-destination-city/) | The last city is never a starting city | [1436](https://leetcode.com/problems/destination-city) |

### 6. Two Pointers

Two fingers on one list. This saves you a second loop.

| # | Question | The trick | LeetCode |
|---:|---|---|---:|
| 92 | [Reverse String](06-two-pointers/092-reverse-string/) | Swap both ends and walk to the middle | [344](https://leetcode.com/problems/reverse-string) |
| 93 | [Valid Palindrome](06-two-pointers/093-valid-palindrome/) | Two fingers, skip everything that is not a letter or digit | [125](https://leetcode.com/problems/valid-palindrome) |
| 94 | [Move Zeroes](06-two-pointers/094-move-zeroes/) | One pointer marks where the next non-zero goes | [283](https://leetcode.com/problems/move-zeroes) |
| 95 | [Remove Duplicates from Sorted Array](06-two-pointers/095-remove-duplicates-from-sorted-array/) | Write a number only when it is new | [26](https://leetcode.com/problems/remove-duplicates-from-sorted-array) |
| 96 | [Remove Element](06-two-pointers/096-remove-element/) | Keep only what is not val | [27](https://leetcode.com/problems/remove-element) |
| 97 | [Merge Sorted Array](06-two-pointers/097-merge-sorted-array/) | Fill from the back with the bigger number | [88](https://leetcode.com/problems/merge-sorted-array) |
| 98 | [Squares of a Sorted Array](06-two-pointers/098-squares-of-a-sorted-array/) | The biggest square is at one of the two ends | [977](https://leetcode.com/problems/squares-of-a-sorted-array) |
| 99 | [Sort Array By Parity](06-two-pointers/099-sort-array-by-parity/) | Swap evens to the front | [905](https://leetcode.com/problems/sort-array-by-parity) |
| 100 | [Is Subsequence](06-two-pointers/100-is-subsequence/) | Move in s only when the letters match | [392](https://leetcode.com/problems/is-subsequence) |
| 101 | [Reverse Vowels of a String](06-two-pointers/101-reverse-vowels-of-a-string/) | Two fingers that stop only at vowels | [345](https://leetcode.com/problems/reverse-vowels-of-a-string) |
| 102 | [Find First Palindromic String in the Array](06-two-pointers/102-find-first-palindromic-string-in-the-array/) | A word equal to its reverse is a palindrome | [2108](https://leetcode.com/problems/find-first-palindromic-string-in-the-array) |

### 7. Sliding Window, Sorting and Greedy

Slide, sort first, or always take the best choice right now.

| # | Question | The trick | LeetCode |
|---:|---|---|---:|
| 103 | [Maximum Average Subarray I](07-window-sorting-greedy/103-maximum-average-subarray-i/) | Slide the window: add one, drop one | [643](https://leetcode.com/problems/maximum-average-subarray-i) |
| 104 | [Best Time to Buy and Sell Stock](07-window-sorting-greedy/104-best-time-to-buy-and-sell-stock/) | Remember the cheapest day so far | [121](https://leetcode.com/problems/best-time-to-buy-and-sell-stock) |
| 105 | [Height Checker](07-window-sorting-greedy/105-height-checker/) | Compare the line with its sorted copy | [1051](https://leetcode.com/problems/height-checker) |
| 106 | [Array Partition](07-window-sorting-greedy/106-array-partition/) | Sort, then take every second number | [561](https://leetcode.com/problems/array-partition) |
| 107 | [Can Make Arithmetic Progression From Sequence](07-window-sorting-greedy/107-can-make-arithmetic-progression-from-sequence/) | Sort, then check that all steps are equal | [1502](https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence) |
| 108 | [Assign Cookies](07-window-sorting-greedy/108-assign-cookies/) | Give the smallest cookie that is enough | [455](https://leetcode.com/problems/assign-cookies) |
| 109 | [Lemonade Change](07-window-sorting-greedy/109-lemonade-change/) | Give the 10 away first, keep the 5s | [860](https://leetcode.com/problems/lemonade-change) |

### 8. Binary Search

Throw away half of the numbers in every step.

| # | Question | The trick | LeetCode |
|---:|---|---|---:|
| 110 | [Binary Search](08-binary-search/110-binary-search/) | Look in the middle and throw half away | [704](https://leetcode.com/problems/binary-search) |
| 111 | [Search Insert Position](08-binary-search/111-search-insert-position/) | Binary search; at the end left is the place | [35](https://leetcode.com/problems/search-insert-position) |
| 112 | [First Bad Version](08-binary-search/112-first-bad-version/) | Bad? The first bad one is here or earlier | [278](https://leetcode.com/problems/first-bad-version) |
| 113 | [Guess Number Higher or Lower](08-binary-search/113-guess-number-higher-or-lower/) | Too high? Go lower. Too low? Go higher | [374](https://leetcode.com/problems/guess-number-higher-or-lower) |
| 114 | [Sqrt(x)](08-binary-search/114-sqrtx/) | Binary search for the biggest number whose square fits | [69](https://leetcode.com/problems/sqrtx) |

### 9. Stacks

A pile where you only touch the top.

| # | Question | The trick | LeetCode |
|---:|---|---|---:|
| 115 | [Valid Parentheses](09-stacks/115-valid-parentheses/) | Push open brackets, pop when one closes | [20](https://leetcode.com/problems/valid-parentheses) |
| 116 | [Remove All Adjacent Duplicates In String](09-stacks/116-remove-all-adjacent-duplicates-in-string/) | Same as the top? Remove both | [1047](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string) |
| 117 | [Baseball Game](09-stacks/117-baseball-game/) | The stack holds all valid scores | [682](https://leetcode.com/problems/baseball-game) |
| 118 | [Maximum Nesting Depth of the Parentheses](09-stacks/118-maximum-nesting-depth-of-the-parentheses/) | Count open brackets, remember the most | [1614](https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses) |
| 119 | [Backspace String Compare](09-stacks/119-backspace-string-compare/) | Type both strings on a stack | [844](https://leetcode.com/problems/backspace-string-compare) |
| 120 | [Next Greater Element I](09-stacks/120-next-greater-element-i/) | Walk to the right until something is bigger | [496](https://leetcode.com/problems/next-greater-element-i) |
| 121 | [Crawler Log Folder](09-stacks/121-crawler-log-folder/) | Count how deep you are; never go above the main folder | [1598](https://leetcode.com/problems/crawler-log-folder) |
| 122 | [Time Needed to Buy Tickets](09-stacks/122-time-needed-to-buy-tickets/) | People in front count fully, people behind one less | [2073](https://leetcode.com/problems/time-needed-to-buy-tickets) |

### 10. Linked Lists

A chain of nodes. Each one points to the next.

| # | Question | The trick | LeetCode |
|---:|---|---|---:|
| 123 | [Reverse Linked List](10-linked-lists/123-reverse-linked-list/) | Turn each arrow around, one at a time | [206](https://leetcode.com/problems/reverse-linked-list) |
| 124 | [Middle of the Linked List](10-linked-lists/124-middle-of-the-linked-list/) | Slow walks 1 step, fast walks 2 | [876](https://leetcode.com/problems/middle-of-the-linked-list) |
| 125 | [Merge Two Sorted Lists](10-linked-lists/125-merge-two-sorted-lists/) | Always take the smaller first node | [21](https://leetcode.com/problems/merge-two-sorted-lists) |
| 126 | [Linked List Cycle](10-linked-lists/126-linked-list-cycle/) | If there is a loop, fast catches slow | [141](https://leetcode.com/problems/linked-list-cycle) |
| 127 | [Remove Duplicates from Sorted List](10-linked-lists/127-remove-duplicates-from-sorted-list/) | Same as the next one? Jump over it | [83](https://leetcode.com/problems/remove-duplicates-from-sorted-list) |
| 128 | [Remove Linked List Elements](10-linked-lists/128-remove-linked-list-elements/) | A dummy node in front makes it easy | [203](https://leetcode.com/problems/remove-linked-list-elements) |
| 129 | [Convert Binary Number in a Linked List to Integer](10-linked-lists/129-convert-binary-number-in-a-linked-list-to-integer/) | value = value * 2 + bit | [1290](https://leetcode.com/problems/convert-binary-number-in-a-linked-list-to-integer) |

### 11. Trees

Nodes with a left and a right side. Your first steps with recursion.

| # | Question | The trick | LeetCode |
|---:|---|---|---:|
| 130 | [Root Equals Sum of Children](11-trees/130-root-equals-sum-of-children/) | Look at node, left and right | [2236](https://leetcode.com/problems/root-equals-sum-of-children) |
| 131 | [Maximum Depth of Binary Tree](11-trees/131-maximum-depth-of-binary-tree/) | 1 + the deeper side | [104](https://leetcode.com/problems/maximum-depth-of-binary-tree) |
| 132 | [Invert Binary Tree](11-trees/132-invert-binary-tree/) | Swap the two sides at every node | [226](https://leetcode.com/problems/invert-binary-tree) |
| 133 | [Binary Tree Preorder Traversal](11-trees/133-binary-tree-preorder-traversal/) | Me first, then left, then right | [144](https://leetcode.com/problems/binary-tree-preorder-traversal) |
| 134 | [Binary Tree Inorder Traversal](11-trees/134-binary-tree-inorder-traversal/) | Left first, then me, then right | [94](https://leetcode.com/problems/binary-tree-inorder-traversal) |
| 135 | [Same Tree](11-trees/135-same-tree/) | Same value, same left, same right | [100](https://leetcode.com/problems/same-tree) |
| 136 | [Symmetric Tree](11-trees/136-symmetric-tree/) | Compare left-left with right-right | [101](https://leetcode.com/problems/symmetric-tree) |
| 137 | [Search in a Binary Search Tree](11-trees/137-search-in-a-binary-search-tree/) | Smaller goes left, bigger goes right | [700](https://leetcode.com/problems/search-in-a-binary-search-tree) |
| 138 | [Path Sum](11-trees/138-path-sum/) | Subtract on the way down | [112](https://leetcode.com/problems/path-sum) |
| 139 | [Univalued Binary Tree](11-trees/139-univalued-binary-tree/) | Compare every node with the root | [965](https://leetcode.com/problems/univalued-binary-tree) |
| 140 | [Range Sum of BST](11-trees/140-range-sum-of-bst/) | Skip the side that cannot be in range | [938](https://leetcode.com/problems/range-sum-of-bst) |

### 12. Bits

How numbers look inside the computer: only 0 and 1.

| # | Question | The trick | LeetCode |
|---:|---|---|---:|
| 141 | [Single Number](12-bits/141-single-number/) | XOR makes pairs disappear | [136](https://leetcode.com/problems/single-number) |
| 142 | [Number of 1 Bits](12-bits/142-number-of-1-bits/) | Look at the last bit, then shift | [191](https://leetcode.com/problems/number-of-1-bits) |
| 143 | [Power of Two](12-bits/143-power-of-two/) | A power of two has exactly one 1-bit | [231](https://leetcode.com/problems/power-of-two) |
| 144 | [Counting Bits](12-bits/144-counting-bits/) | bits[i] = bits[i // 2] + last bit | [338](https://leetcode.com/problems/counting-bits) |
| 145 | [Hamming Distance](12-bits/145-hamming-distance/) | XOR marks the differences, then count the 1s | [461](https://leetcode.com/problems/hamming-distance) |
| 146 | [XOR Operation in an Array](12-bits/146-xor-operation-in-an-array/) | Make each number and XOR it in | [1486](https://leetcode.com/problems/xor-operation-in-an-array) |

### 13. Dynamic Programming

Use the answers you already have to find the next one.

| # | Question | The trick | LeetCode |
|---:|---|---|---:|
| 147 | [Fibonacci Number](13-dynamic-programming/147-fibonacci-number/) | You only need the last two numbers | [509](https://leetcode.com/problems/fibonacci-number) |
| 148 | [Climbing Stairs](13-dynamic-programming/148-climbing-stairs/) | ways(n) = ways(n−1) + ways(n−2) | [70](https://leetcode.com/problems/climbing-stairs) |
| 149 | [Min Cost Climbing Stairs](13-dynamic-programming/149-min-cost-climbing-stairs/) | Pay for this step + the cheaper way to get here | [746](https://leetcode.com/problems/min-cost-climbing-stairs) |
| 150 | [Pascal's Triangle](13-dynamic-programming/150-pascals-triangle/) | Each number = the two above it, added | [118](https://leetcode.com/problems/pascals-triangle) |
