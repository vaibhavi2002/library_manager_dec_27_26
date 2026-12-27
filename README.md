# Campus Library Management System

A small Python 3.12+ command-line demonstration of object-oriented programming. It models books, magazines, and DVDs, tracks item availability, and lets members borrow and return items with type-specific late fees.

## Project files

- `models.py` defines the abstract `LibraryItem` parent class, the `Book`, `Magazine`, and `DVD` item classes, and the `Member` class.
- `main.py` runs a demonstration of borrowing, returning, invalid operations, polymorphic late-fee calculations, and availability encapsulation.
- `output.txt` contains the captured output from running the demonstration.

## Run

From this directory, run:

```bash
python3 main.py
```

No external packages are required.

## Late-fee rates

| Item | Fee per late day |
|---|---:|
| Book | Rs 2 |
| Magazine | Rs 1 |
| DVD | Rs 5 |

## Reflection

### Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?

`LibraryItem` is abstract because it provides shared item behavior while requiring each concrete item type to define its own late-fee calculation. If `DVD` does not implement `late_fee()`, it remains abstract, and Python raises a `TypeError` if you try to create a `DVD` object.

### What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?

Reading `item.__available` from outside the class raises an `AttributeError` because Python name-mangles the double-underscore attribute. The `is_available()` method is the intended way to check availability without accessing the internal attribute directly.

### What is the difference between `LibraryItem.total_items` and `self.title`?

`LibraryItem.total_items` is a class variable shared by all library items, so it tracks a count across item instances. `self.title` is an instance variable, so each item object stores its own title.
