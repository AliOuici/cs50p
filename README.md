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

### Playback Speed
**Problem:** Prompt the user for text and print it with each space replaced by `...`.

**How I solved it:**
1. I used `input()` to get the text from the user.
2. I used `.replace(" ", "...")` to replace every space with three dots.
3. I printed the result with `print()`.

**Tests I ran:**
- `This is CS50` prints `This...is...CS50`
- `Hello world` prints `Hello...world`
- `CS50` prints `CS50`

**What I learned:** `.replace()` takes two arguments, the old text and the new text, and it returns a new string instead of changing the original.

### Making Faces
**Problem:** Convert `:)` and `:(` in the user's text into emoji faces.

**How I solved it:**
1. `main()` gets the text with `input()` and passes it to `convert()`.
2. `convert()` uses `.replace()` twice, one for each face, and returns the new text.
3. `main()` prints the result.

**Tests I ran:**
- `Hello :)` prints `Hello 🙂`
- `Goodbye :(` prints `Goodbye 🙁`
- `:) :(` prints `🙂 🙁`

**What I learned:** a function takes a value, works on it, and sends the result back with `return`.

### Einstein
**Problem:** Ask the user for a mass in kilograms and print the equivalent energy in joules using `E = mc²`.

**How I solved it:**
1. I used `input()` and converted the answer to an integer with `int()`, because `input()` returns a string and strings can't be multiplied.
2. I stored the speed of light, `300000000` m/s, in the variable `c`.
3. I calculated the energy with `m * c ** 2`. The `**` operator is the power, and it applies only to `c`.
4. I printed the result in the format `E: <number>`.

**Tests I ran:**
- `1` prints `E: 90000000000000000`
- `14` prints `E: 1260000000000000000`
- `50` prints `E: 4500000000000000000`

**What I learned:** `^` is not the power operator in Python, `**` is. Parentheses change the meaning of a formula, so `(m*c)**2` is not the same as `m*c**2`. I also learned to compare my output with the demo character by character.