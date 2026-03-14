# itertools.chain

Combines multiple iterables into a single sequence without building a new list in memory. See [itertools — Python docs](https://docs.python.org/3/library/itertools.html#itertools.chain).

## Usage

```python
from itertools import chain
chain(iterable1, iterable2, ...)
```

## Covered

- Chaining lists of different types
- Flattening a list of lists with `chain(*list_of_lists)`
- Memory efficiency — `chain` returns a lazy iterator

## Run

```bash
python itertools_chain.py
```
