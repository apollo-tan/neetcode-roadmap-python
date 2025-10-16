# Neetcode Roadmap Python

Taking on the https://neetcode.io/roadmap challenge in Python.

In the future, I aim to explore other languages such as C++ and Java to familiarise myself with them.

I'll write down any noteworthy learning points here as well for my own reference as well as the benefit of anyone perusing through this repository. I decided to make this repository public to keep myself accountable while also preparing myself for contributing to an open-source environment.

We'll tackle each topic in the roadmap following topological order.

## Objectives

### Advanced Python Syntax 

I aim to utilise more advanced python syntax and features that not only make the code cleaner and more concise, but occasionally more efficient as well. This includes 

- [ ] List, Diciontary and Set Comprehensions
- [ ] Lambda Expressions
- [ ] Multiple Assignments
- [ ] Generator Expressions
- [ ] `@cache` decorator for memoisation

### Use Iterative over Recursive Solutions

While recursive solutions, especially for Dynamic Programming and Graph problems, are easier to formulate and conceptualise, iterative solutions are often more efficient.

Hence, one motivation for this challenge is to try to come up with the iterative version for any recurisve solution that I came up with initially.

### Generous use of Type Hinting

Finally, while controversial, I intend to include as much type information as possible in my solution to improve readability and help me identify problems earlier. This is to contribute to my mastery of Python as a language.

## Learning Points

### Python Strings are Iterable

Today I learnt that Strings in Python are iterable. Hence, they can be iterated over using a for loop, and they can be passed into `sorted` function which outputs a new string where the characters of the original string is now in sorted order.

### Python sort methods uses TimSort

I also learnt that Python `sorted` helper function uses [TimSort](https://en.wikipedia.org/wiki/Timsort) under the hood, which is a hybrid of insertion sort + merge sort, and has an average time complexity of O(nlogn).

### Python Dictionary Comprehensions

Today (14 October 2025) I learnt how to use Dictionary Comprehensions for the first time while attempting the [Two Sum](https://leetcode.com/problems/two-sum/) problem on LeetCode. 

Instead of doing the following: 

```python
num_map = {}
for index, num in enumerate(nums):
    num_map[num] =  index
```

I decided to be more fancy and did this instead:

```python
num_map = {num: index for index, num in enumerate(nums)}
```

Isn't this one-liner alternative so much neater and more concise?

### Default Dictionary

While attempting the [Group Anagrams](https://leetcode.com/problems/group-anagrams/) problem, 
I had a refresher on what `defaultdict` does and how to use it.

First, as defaultdict is not available automatically, we must import it from the `collections` module.
```python
from collections import defaultdict
```

Next, we instantiate a defaultdict by passing in the default factory (a callable that will be called to retrive the default value to be assigned to a new key when an attempt to access it is made) as the only constructor argument.

```python
anagram_grps = defaultdict(list)
```

#### Accessing Values of Dictionary as List
Calling he `.values()` method actually returns a `dict_values` object which provides a dynamic view of the values in a dictionary. It is NOT a list, and is hence NOT subscriptable. Instead, it's an iterable. Therefore, if we need to return the values of the dictionary as a list, we first need to convert it using the `list()` constructor, which effectively accepts an iterable as input..

```python
return anagram_grps.values() # ❌ wrong, returns a `dict_view` 

return list(anagram_grps.values()) # ✅ correct, returns a list
```