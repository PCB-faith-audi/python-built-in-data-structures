# Python Built‑in Data Structures (Practice + Mini Tasks)

A small learning workspace for **Python’s core built‑in data structures**—with short, runnable examples and a set of mini tasks you can run individually or as one combined program.

## What you’ll learn

- **Lists**: indexing, slicing, append/extend, delete/remove, iteration, list comprehensions
- **Tuples**: single‑item tuples, indexing, basic tuple methods
- **Sets**: uniqueness, add/update, discard, iteration, union/intersection/difference
- **Dictionaries**: create/update/delete, membership tests (keys), iteration over keys/values
- **Strings**: slicing, iteration, comparisons, immutability, formatting

## Quick start

From the project root:

```bash
python lists.py
python tuples.py
python sets.py
python dictionaries.py
python string.py
```

> Tip: Some scripts demonstrate common errors (like `KeyError` / `TypeError`) but they’re handled so the program continues.

## Project structure

```text
.
├── dictionaries.py
├── lists.py
├── sets.py
├── string.py
├── tuples.py
└── tasks/
    ├── combined,py
    ├── favorite-book-tuple.py
    ├── list-of-integers-and-sum.py
    ├── person-info-dict.py
    ├── sets-and-common-elements.py
    └── words-with-odd-no-characters.py
```

## File guide

### `lists.py`
Covers:
- Creating lists (empty + mixed types)
- Indexing & slicing (including negative indices)
- `append()` and `extend()`
- Removing items with `del` and `remove()`
- Iteration with `for`
- List comprehension (squares example)

### `tuples.py`
Covers:
- Why `("hello")` is a string, but `("hello",)` is a tuple
- Indexing and negative indexing
- Tuple methods: `count()` and `index()`

### `sets.py`
Covers:
- Creating sets and seeing how duplicates are removed
- The difference between `{}` (dict) and `set()` (empty set)
- Adding (`add`) and bulk updates (`update`)
- Removing with `discard()`
- Common operations: union (`|`), intersection (`&`), difference (`-`), symmetric difference (`^`)
- Equality comparisons

### `dictionaries.py`
Covers:
- Creating dictionaries with different key/value types
- Adding new key/value pairs
- Deleting keys and deleting a dictionary
- Accessing values by key
- Membership tests (`in`) check **keys**, not values
- Iteration over keys

### `string.py`
Covers:
- Indexing, slicing, iteration, length (`len`)
- String comparison and concatenation
- Membership tests (`in`)
- Escape sequences / quoting strings safely
- f‑strings
- **Immutability**: shows that `message[0] = 'h'` fails, and how to build a new string instead

## Tasks (mini exercises)

All tasks live in `tasks/`.

### Run tasks individually

```bash
python tasks/list-of-integers-and-sum.py
python tasks/favorite-book-tuple.py
python tasks/person-info-dict.py
python tasks/sets-and-common-elements.py
python tasks/words-with-odd-no-characters.py
```

### Run all tasks together

There is a combined program:

```bash
python "tasks/combined,py"
```

It runs:
1. **List of integers + sum** (input: space‑separated integers)
2. **Favorite books tuple** (prints each book)
3. **Person info dictionary** (name/age/favorite_color)
4. **Sets + common elements** (intersection of two integer sets)
5. **Odd‑length words** (filters a list using list comprehension)

## Notes / common gotchas

- **Strings are immutable**: you can’t assign to `message[0]`.
- **`{}` is an empty dict**, not an empty set. Use `set()`.
- **Dictionary membership tests** (`x in my_dict`) check keys.
- **Sets/dicts are not ordered** the way lists are (printing may look “shuffled”).
- A **single‑item tuple** must include a trailing comma: `("hello",)`.

## Suggested next steps

- Add your own examples (e.g., `.pop()`, `.get()`, `.update()` on dicts).
- Turn the task scripts into functions + add a simple menu.
- Write a few unit tests (optional) to practice verification.
