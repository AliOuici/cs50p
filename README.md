# CS50P: Introduction to Programming with Python

My solutions to the CS50P problem sets, with notes on how I solved each one.

## Problem Set 0

### Indoor Voice
**Problem:** Prompt the user for text and print it in lowercase. Punctuation and spaces must stay unchanged.

**How I solved it:**
1. I used `input()` to get the text and stored it in a variable called `text`.
2. I used the string method `.lower()` to convert every letter to lowercase. It leaves numbers, punctuation, and spaces untouched.
3. I printed the result with `print()`.

**Tests I ran:**
- `HELLO` prints `hello`
- `THIS IS CS50` prints `this is cs50`
- `50` prints `50`

**What I learned:** string methods are called with a dot after the variable, and `input()` always returns a string.