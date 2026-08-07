# Python Strings and Conditionals Quick Reference

## Strings
A string is an ordered, immutable sequence of characters.

*   **Concatenation**: Joins two strings together using the `+` operator.
*   **Length**: Returns the total number of characters in a string using `len()`.
*   **Indexing**: Accesses a character at a specific position (starts at `0` from the left, `-1` from the right).
*   **Slicing**: Extracts a substring using `[start:end]` (includes the start index, excludes the end index).

### Key String Methods
*   `str.endswith("x")`: Returns `True` if the string ends with `x`, otherwise `False`.
*   `str.count("x")`: Returns the total number of times `x` appears in the string.
*   `str.capitalize()`: Capitalizes the very first character of the string.
*   `str.find("x")`: Returns the index of the first occurrence of `x`, or `-1` if not found.
*   `str.replace(old, new)`: Replaces occurrences of a substring with a new substring.

## Conditional Statements
Conditional statements (`if`, `elif`, `else`) direct the program to execute different code blocks based on specific conditions.