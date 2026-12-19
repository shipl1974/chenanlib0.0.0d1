# Chenanlib

Python 3.10+ · 0.0.0.dev1 · Standard library only at runtime

Use `chenanoriginal` for everyday operations on lists, tuples, strings,
files and console input. Use its sibling `int_float_edition` for numeric
iterables and parsing.

## Quick start

From the repository root, run `python -m pip install -e .`.

```pycon
>>> from chenanlib.chenanoriginal import arraytools, stringtools
>>> from chenanlib.int_float_edition import find_max, mean, parse_number
>>> data = [parse_number(s) for s in "3 1.5 3 -2".split()]
>>> arraytools.unique(data)
[3, 1.5, -2]
>>> find_max(data)
3
>>> mean(data)
1.375
>>> arraytools.chunks((1, 2, 3, 4, 5), 2)
[(1, 2), (3, 4), (5,)]
>>> stringtools.between("score=[95]", "[", "]")
'95'

```

## Packages

Each function lives in its own file and is exported by its package's
`__init__.py`. For example, both of these imports work.

```pycon
>>> from chenanlib.chenanoriginal.mathtools import digit_sum
>>> from chenanlib.chenanoriginal.mathtools.digit_sum import digit_sum
>>> digit_sum(-123)
6

```

| Package under chenanlib | Functions |
| --- | --- |
| [chenanoriginal.arraytools](chenanlib/chenanoriginal/arraytools/) | find_max, find_min, find_odd, find_even, unique, chunks |
| [chenanoriginal.mathtools](chenanlib/chenanoriginal/mathtools/) | clamp, digit_sum, is_square, is_even |
| [chenanoriginal.IOtools](chenanlib/chenanoriginal/IOtools/) | read_int, read_ints, print_lines |
| [chenanoriginal.filetools](chenanlib/chenanoriginal/filetools/) | count_lines, read_lines, write_lines, list_files |
| [chenanoriginal.stringtools](chenanlib/chenanoriginal/stringtools/) | clean_spaces, between, is_palindrome |
| [int_float_edition](chenanlib/int_float_edition/) | find_max, find_min, mean, median, parse_number |

Array extrema accept comparable list or tuple items. Numeric extrema also
accept one-shot iterators. Empty extrema and means raise ValueError.
`median` accepts one-shot iterators too and raises `statistics.StatisticsError`
for empty input.
The parity filters preserve order and return lists. For missing dictionary
keys, use `from chenanlib.chenanoriginal import MISSING` and compare by identity.

## Console and files

```python
from chenanlib.chenanoriginal import IOtools, filetools

values = IOtools.read_ints("Enter integers separated by spaces: ")
filetools.write_lines("numbers.txt", map(str, values))
IOtools.print_lines(filetools.read_lines("numbers.txt"))
```

Files use UTF-8 by default. Writing an existing file raises FileExistsError
unless you explicitly pass `overwrite=True`.

## Migration

Replace `chenanlib.arraytools.originaledit` with
`chenanlib.chenanoriginal.arraytools`. Replace the old
`chenanlib.arraytools.ifeedit.find_max_ife` with
`chenanlib.int_float_edition.find_max`. The top-level shortcuts
`chenanlib.find_max_ife`, `chenanlib.find_even` and `chenanlib.find_odd` remain available.

## Tests

```sh
python -m unittest discover -s tests -v
python -m doctest README.md
```
