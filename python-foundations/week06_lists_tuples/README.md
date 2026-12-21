# Week 06: Lists and tuples

**Learn:** Creating, indexing, slicing, `append`, `extend`, `remove`, `sort`, nested lists and tuple immutability.

**Read:** [Data structures](https://docs.python.org/3/tutorial/datastructures.html), [Sorting how-to](https://docs.python.org/3/howto/sorting.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week06.py
```

## 2. Assignment

File: [case_collection.py](case_collection.py)

Store test cases as tuples in a list. Filter the failures, sort by duration and extract the slowest five.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
first = [1, 2]
second = first
second.append(3)
print(first)
```

<details><summary>Answer</summary>

```text
[1, 2, 3]
```

Both names refer to the same list. Use `first.copy()` for a separate one.

</details>

**Question 2**

```python
items = [3, 1, 2]
print(items.sort())
print(items)
```

<details><summary>Answer</summary>

```text
None
[1, 2, 3]
```

`sort()` changes the list and returns `None`; `sorted()` returns a new list.

</details>

**Question 3**

```python
items = [10, 20, 30]
print(items[1:10], items[-1])
print(items[5])
```

<details><summary>Answer</summary>

```text
[20, 30] 30
IndexError: list index out of range
```

Slices tolerate positions that are out of range; indexing does not.

</details>

**Question 4**

```python
items = [1]
items.append([2, 3])
items.extend([4, 5])
print(items)
```

<details><summary>Answer</summary>

```text
[1, [2, 3], 4, 5]
```

`append` adds one item; `extend` adds each item.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. When would you choose a tuple over a list?
2. What is the difference between `sort()` and `sorted()`?
3. How do you avoid index errors with empty or short lists?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] I can explain my choice of list or tuple
- [ ] Empty and short lists cause no index errors
- [ ] I demonstrated the main list operations
