# Python Beginner's Learning Guide

Welcome to Python! This guide is written for **complete beginners** with zero prior programming experience. Every concept, example, and tip here is built directly from the practice files in this folder (`01_PYTHON_LEARNING_PV`), explained step by step from a senior Python developer's perspective.

---

## Folder Map (What Is in This Folder?)

| File | What You Will Learn | Status / Notes |
| --- | --- | --- |
| [01_HW_DT_TC.py](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/01_HW_DT_TC.py) | `print()`, virtual environments, `input()`, data types, `type()`, type casting, average calculation | Runnable as-is |
| [02_Addition.py](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/02_Addition.py) | Taking two integer inputs, addition (`+`), subtraction (`-`) | Runnable as-is |
| [03_Variables.py](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/03_Variables.py) | Rules and conventions for naming variables | Has intentional invalid lines uncommented — see [Why `03_Variables.py` Fails to Run](#why-03_variablespy-fails-to-run) |
| [04_Operators.py](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/04_Operators.py) | Arithmetic, comparison, and logical operators (`and`, `or`, truth tables) | Runnable as-is |
| [05_Conditional.py](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/05_Conditional.py) | Conditional statements (`if`, `if-else`, `if-elif-else`), voting, loan, even/odd, grading | Runnable as-is |
| [python.md](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/python.md) | Brief notes on future/advanced topics (Pydantic, Enum, Motor, Async vs Sync) | Previewed in [Looking Ahead](#12-looking-ahead-notes-from-pythonmd) |

**Recommended reading order:** Start with `01_HW_DT_TC.py` → `03_Variables.py` → `02_Addition.py` → `04_Operators.py` → `05_Conditional.py` → practice exercises → `python.md` preview.

---

## 1. Before You Run Code: Virtual Environments

Before running any Python project, developers isolate its packages inside a **virtual environment** (usually named `.venv`).

### Why do we need a virtual environment?
Imagine you have two Python apps on the same computer:
- **App A** needs an older version of a library.
- **App B** needs a newer version of the same library.

If both apps share one global Python installation, their dependencies collide. A virtual environment gives each project its own separate folder ("box") for its Python interpreter and installed libraries, so **Project A and Project B never interfere with each other**.

> **Senior Dev Note:** A virtual environment is **not** a full Docker container or virtual machine — it is simply an isolated directory on your computer that keeps a project's Python packages separate.

### Option A: Using built-in `venv`

```bash
# 1. Create a virtual environment named .venv
python3 -m venv .venv

# 2. Activate it
# On macOS / Linux:
source .venv/bin/activate
# On Windows (Command Prompt):
.venv\Scripts\activate
# On Windows (PowerShell):
.venv\Scripts\Activate.ps1

# 3. Run your Python file
python 01_HW_DT_TC.py
```

### Option B: Using `uv` (modern, fast Python tool)

```bash
# 1. Initialize a project (creates pyproject.toml)
uv init .

# 2. Create/activate virtual environment (optional if using `uv run`)
uv venv
source .venv/bin/activate

# 3. Run your Python file (`uv run` automatically uses the project environment)
uv run 01_HW_DT_TC.py
```

> **Tip:** When a virtual environment is active, your terminal usually shows `(.venv)` at the start of the prompt. Type `deactivate` when you want to exit it.

---

## 2. Comments, Output (`print`), and Input (`input`)

Source: [01_HW_DT_TC.py](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/01_HW_DT_TC.py)

### Comments (`#`)
Anything after `#` on a line is ignored by Python. Developers use comments to explain **why** the code exists or leave notes for humans.

```python
# This line is a comment — Python skips it
print("Hello World")  # You can also put a comment after code
```

### Printing to the screen with `print()`
In `01_HW_DT_TC.py`:
```python
print("Hello World")
print("Hi this is Gurushantha")
print("Hi hope you are doing well")
```

**Important correction:** `print` is a **built-in function**, not a Python keyword. Notice the parentheses `()` — in Python, parentheses are how you *call* (run) a function.

You can also print multiple items separated by commas. Python automatically adds a single space between them:
```python
print("Welcome", name)
```

### Taking user input with `input()`
In `01_HW_DT_TC.py`:
```python
name = input("Enter your name")
print("Welcome", name)
```

What happens step by step:
1. Python displays `Enter your name` and pauses.
2. You type something (for example, `Guru`) and press **Enter**.
3. Python stores `"Guru"` in the variable `name`.
4. `print("Welcome", name)` outputs: `Welcome Guru`.

> **Pro Tip:** Add a colon and trailing space inside your prompt string — `input("Enter your name: ")` — so the user's typing doesn't stick right against the last word!

> **Golden Rule:** `input()` **always returns a string (`str`)**, even if the user types digits like `10` or `25.5`.

---

## 3. Data Types & Checking Types (`type()`)

Source: [01_HW_DT_TC.py](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/01_HW_DT_TC.py)

Every value in Python has a **data type** that tells Python what kind of data it is and what operations make sense on it.

### The 4 Core Beginner Data Types

| Data Type | Python Name | Description | Examples |
| --- | --- | --- | --- |
| Integer | `int` | Whole numbers (positive, negative, or zero) — no decimal point | `23`, `87`, `34`, `-5`, `0` |
| Float | `float` | Numbers with a decimal point | `23.5`, `14.3`, `16.4`, `5.9` |
| String | `str` | Text enclosed in double quotes `"..."` or single quotes `'...'` | `"Guru"`, `'Ram'`, `"Python"`, `"10"` |
| Boolean | `bool` | Logical truth value — **only two values exist** | `True`, `False` |

> **Senior Dev Clarification on Booleans:**
> In Python, the **only** Boolean values are `True` and `False` (capitalized).
> - `0` and `1` are **integers** (`int`), though Python treats `0` as "falsy" and `1` as "truthy" in conditions.
> - `"yes"` and `"no"` are **strings** (`str`), **not** Booleans.

### Checking a value's type with `type()`
In `01_HW_DT_TC.py`:
```python
age = 22
height = 5.9
name = "Python"
student = True

print(type(age))      # <class 'int'>
print(type(height))   # <class 'float'>
print(type(name))     # <class 'str'>
print(type(student))  # <class 'bool'>
```

Think of `type()` as your magnifying glass whenever you're unsure what kind of value a variable holds.

---

## 4. Type Casting (Converting Data Types)

Source: [01_HW_DT_TC.py](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/01_HW_DT_TC.py)

**Type casting** means converting a value from one data type to another (using `int()`, `float()`, `str()`, or `bool()`).

### The Classic Beginner Surprise: `"10" + "20"` = `"1020"`
In `01_HW_DT_TC.py`:
```python
num1 = input("Enter First Number")   # Suppose user types 10 -> stored as "10" (str)
num2 = input("Enter second number")  # Suppose user types 20 -> stored as "20" (str)

print(num1 + num2)
# Output: 1020  (NOT 30!)
```

**Why did this happen?**
Because `input()` always returns text (`str`). The `+` operator between two strings **joins (concatenates)** them together instead of doing math.

### The Fix: Convert While Taking Input
```python
num3 = int(input("Enter first number: "))   # "10" -> 10 (int)
num4 = int(input("Enter second number: "))  # "20" -> 20 (int)

print(num3 + num4)
# Output: 30
```

### Converting a Number to a String
```python
marks = 95
print(type(marks))  # <class 'int'>

marks = str(marks)
print(type(marks))  # <class 'str'>
```

### Worked Example: Average of 3 Marks
In `01_HW_DT_TC.py`, the marks can have decimals (like `85.5`), so we use `float()` instead of `int()`:
```python
s1 = float(input("Enter s1 marks: "))
s2 = float(input("Enter s2 marks: "))
s3 = float(input("Enter s3 marks: "))

total = s1 + s2 + s3
average_of_students = total / 3

print("Average of Students:", average_of_students)
```

> **Note:** In `01_HW_DT_TC.py`, the variable was named `sum`. It works, **but** `sum` is already a built-in Python function (`sum([1, 2, 3])`). Overwriting built-in names is called **shadowing**. Prefer names like `total` or `total_marks`.

> **Bonus Formatting Tip:** To display the average rounded to 2 decimal places, use an **f-string**:
> ```python
> print(f"Average of Students: {average_of_students:.2f}")
> ```

---

## 5. Variables & Naming Rules

Source: [03_Variables.py](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/03_Variables.py)

A **variable** is like a labeled storage box that holds a value. If you change the value stored in the box in one place, everywhere you use that variable automatically gets the updated value.

### The 8 Rules & Best Practices for Variable Names

#### Must-Follow Rules (Python gives a `SyntaxError` if you break these)

1. **Must start with a letter (`a-z`, `A-Z`) or an underscore (`_`).**
   - Valid: `name = "guru"`, `_temp = 10`
   - Invalid: `1name = "g1"`

2. **Cannot start with a number.**
   - Invalid: `2name = "g2"`

3. **Can contain only letters, numbers, and underscores.**
   - Allowed: `A-Z`, `a-z`, `0-9`, `_`
   - Invalid: `user-name`, `user@name`, `price$`

4. **Cannot contain spaces.**
   - Invalid: `student name = "john"`
   - Valid: `student_name = "john"`

5. **Cannot be a Python keyword.**
   Keywords are reserved words that form Python's grammar, such as:
   `if`, `else`, `elif`, `for`, `while`, `def`, `return`, `import`, `class`, `True`, `False`, `None`
   - Invalid: `if = 10`, `for = "guru"`, `class = 10`

#### Important Behavior to Know

6. **Variables are case-sensitive.**
   These are **three completely different variables**:
   ```python
   name = "Guru"
   Name = "g1"
   NAME = "f1"
   ```

#### Style & Best Practices (PEP 8 — How Senior Devs Write Python)

7. **Use meaningful, descriptive names.**
   - Poor practice (works, *not* a syntax error, just hard to read): `a = 100`, `b = "guru"`
   - Good practice: `student_score = 100`, `student_name = "guru"`

8. **Use `snake_case` for variable names.**
   | Style | Example | Where Python Uses It |
   | --- | --- | --- |
   | `snake_case` | `student_name` | **Variables & functions** (standard convention) |
   | `camelCase` | `studentName` | Common in JavaScript/Java (not standard in Python) |
   | `PascalCase` | `StudentName` | **Classes** (e.g., `TaskStatus` in `python.md`) |
   | `UPPER_SNAKE_CASE` | `MAX_MARKS` | Constants |

   > **Small Clarification on `03_Variables.py`:** `StudentName` is actually **PascalCase** (UpperCamelCase), whereas `studentName` is **camelCase**.

### Why `03_Variables.py` Fails to Run
If you run `python 03_Variables.py` right now, Python will stop with a `SyntaxError` because these two lines are **not commented out**:
```python
1name="g1"
2name="g2"
```
To make `03_Variables.py` runnable, comment them out with `#`:
```python
# 1name = "g1"
# 2name = "g2"
```

---

## 6. Putting It Together: Simple Calculator

Source: [02_Addition.py](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/02_Addition.py)

Let's walk through a complete small program that combines everything so far:

```python
# 1. Take two integer inputs from the user
num1 = int(input("Enter your first number: "))
num2 = int(input("Enter your second number: "))

# 2. Addition
total = num1 + num2
print("Sum =", total)

# 3. Subtraction
diff = num1 - num2
print("Subtraction difference =", diff)
```

### Sample Run
```text
Enter your first number: 15
Enter your second number: 4
Sum = 19
Subtraction difference = 11
```

### Bonus: All Basic Arithmetic Operators in Python

| Operator | Meaning | Example (`15` and `4`) | Result |
| --- | --- | --- | --- |
| `+` | Addition | `15 + 4` | `19` |
| `-` | Subtraction | `15 - 4` | `11` |
| `*` | Multiplication | `15 * 4` | `60` |
| `/` | Division (always returns `float`) | `15 / 4` | `3.75` |
| `//` | Floor division (whole number part) | `15 // 4` | `3` |
| `%` | Modulus (remainder) | `15 % 4` | `3` |
| `**` | Exponent (power) | `2 ** 3` | `8` |

---

## 7. Operators in Depth (Arithmetic, Comparison & Logical)

Source: [04_Operators.py](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/04_Operators.py)

Operators are special symbols or keywords that tell Python to perform an action on values or variables.

### 7.1 Arithmetic Operators (Math)

| Operation | Correct Python Symbol | Example | Output | Note |
| --- | --- | --- | --- | --- |
| Addition | `+` | `10 + 2` | `12` | |
| Subtraction | `-` | `10 - 2` | `8` | |
| Multiplication | `*` | `10 * 2` | `20` | |
| Division | `/` *(forward slash)* | `10 / 2` | `5.0` | **Always** returns a `float` in Python 3 |
| Modulus (remainder) | `%` | `10 % 2` | `0` | Great for checking even (`n % 2 == 0`) or odd |
| Floor division | `//` *(double forward slash)* | `10 // 3` | `3` | Drops the decimal part (rounds down) |
| Exponent (power) | `**` | `2 ** 3` | `8` | `2` raised to the power of `3` |

> **Senior Dev Corrections for `04_Operators.py`:**
> - **Use forward slashes (`/` and `//`), NOT backslashes (`\` and `\\`)!** Backslashes do not divide in Python.
> - **`10 / 2` gives `5.0` (a `float`), not `5` (an `int`).** Use `10 // 2` if you want integer quotient `5`.
> - **`ceil` is NOT a Python operator** — it is a function in Python's built-in `math` module:
>   ```python
>   import math
>
>   print(math.ceil(4.2))   # 5  (always rounds UP)
>   print(math.floor(4.8))  # 4  (always rounds DOWN)
>   print(round(4.5))       # 4  (rounds to nearest even on ties)
>   ```
> - **Spelling note:** Subtraction (`-`), Exponent (`**`), False (`False`).

### 7.2 Comparison Operators

Comparison operators compare two values and **always return a Boolean (`True` or `False`)**.

From `04_Operators.py`:
```python
a = 100
b = 200

print(a == b)  # False (equal to)
print(a != b)  # True  (not equal to)
print(a < b)   # True  (less than)
print(a > b)   # False (greater than)
print(a >= b)  # False (greater than or equal to)
print(a <= b)  # True  (less than or equal to)
```

| Operator | Meaning | `100` vs `200` |
| --- | --- | --- |
| `==` | Equal to | `False` |
| `!=` | Not equal to | `True` |
| `<` | Less than | `True` |
| `>` | Greater than | `False` |
| `>=` | Greater than or equal to | `False` |
| `<=` | Less than or equal to | `True` |

> **Classic Beginner Trap (`=` vs `==`):**
> - Single `=` **assigns** a value to a variable: `a = 100`
> - Double `==` **compares** two values: `a == 100` → `True`

### 7.3 Logical Operators (`and`, `or`, `not`)

Logical operators combine Boolean expressions (conditions) to produce a single `True` or `False` result.

#### `and` — True ONLY when **both** sides are `True`

| A | B | `A and B` |
| --- | --- | --- |
| `True` | `True` | **`True`** |
| `True` | `False` | `False` |
| `False` | `True` | `False` |
| `False` | `False` | `False` |

#### `or` — True when **at least one** side is `True`

| A | B | `A or B` |
| --- | --- | --- |
| `True` | `True` | **`True`** |
| `True` | `False` | **`True`** |
| `False` | `True` | **`True`** |
| `False` | `False` | `False` |

#### `not` — Flips the Boolean value *(bonus: the 3rd logical operator)*

| A | `not A` |
| --- | --- |
| `True` | `False` |
| `False` | `True` |

#### Step-by-Step Trace of Examples in `04_Operators.py`

Given `a = 100`, `b = 200`, `c = 300`:

```python
print(a >= b and c <= b)
# Step 1: 100 >= 200 -> False
# Step 2: 300 <= 200 -> False
# Step 3: False and False -> False

print(a <= b and c >= b)
# Step 1: 100 <= 200 -> True
# Step 2: 300 >= 200 -> True
# Step 3: True and True -> True

print(a <= b or c <= b)
# Step 1: 100 <= 200 -> True
# Step 2: 300 <= 200 -> False
# Step 3: True or False -> True

print(a <= b or c >= b)
# Step 1: 100 <= 200 -> True
# Step 2: 300 >= 200 -> True
# Step 3: True or True -> True
```

> **Comment Style Note:** In `04_Operators.py`, lines like `# // False` work only because `#` starts a Python comment — everything after `#` is ignored. In Python, do **not** use `//` for comments (that's Java/JavaScript/C style, and in Python `//` means floor division!). Just write `# False`.

---

## 8. Conditional Statements (`if`, `if-else`, `if-elif-else`)

Source: [05_Conditional.py](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/05_Conditional.py)

Conditional statements let your program **make decisions** — running different blocks of code depending on whether a condition evaluates to `True` or `False` (using the comparison and logical operators from Section 7!).

### Two Golden Syntax Rules in Python
1. **End the condition line with a colon (`:`).**
2. **Indent the code block inside it with 4 spaces.** Unlike languages like Java/C/JavaScript that use `{ }`, Python uses **indentation** to know which lines belong inside `if`, `elif`, or `else`. Forgetting indentation raises an `IndentationError`.

### 8.1 The `if` Statement (Run Only When True)

Use `if` when you want something to happen **only** if a condition is `True`. If it is `False`, Python simply skips the indented block and moves on.

From `05_Conditional.py` (Ex 1 & Ex 2):
```python
# Ex 1: Voting eligibility
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote")

# Ex 2: Loan eligibility
balance = float(input("Enter your bank balance: "))
if balance <= 20000:
    print("You are not eligible to take a loan")
```

> **Senior Dev Boundary Check (`<` vs `<=`):**
> In Ex 2, `balance <= 20000` means someone with **exactly** `20000` is also marked **not eligible**. Always double-check whether your requirement means "less than `20000`" (`<`) or "less than or equal to `20000`" (`<=`)!

### 8.2 The `if-else` Statement (Choose Between Two Paths)

Use `if-else` when you have **exactly two outcomes**: one if the condition is `True`, and a fallback (`else`) if it is `False`.

From `05_Conditional.py` (Ex 3 & Ex 4):
```python
# Ex 3: Voting eligibility with fallback
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")

# Ex 4: Even or Odd (using % from 04_Operators.py!)
number = int(input("Enter a number: "))
if number % 2 == 0:
    print("Number is even")
else:
    print("Number is odd")
```

**How Ex 4 works:**
- If you enter `8`: `8 % 2` is `0` → `0 == 0` is `True` → prints `"Number is even"`.
- If you enter `7`: `7 % 2` is `1` → `1 == 0` is `False` → runs `else` → prints `"Number is odd"`.

### 8.3 The `if-elif-else` Chain (Multiple Conditions)

`elif` is short for **"else if"**. Use it when you have **three or more** mutually exclusive choices. Python checks each condition **from top to bottom** and runs **only the FIRST one that is `True`**, skipping all the rest.

From `05_Conditional.py` (Ex 5):
```python
marks = int(input("Enter your marks: "))
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("The student has failed the examination")
```

```mermaid
flowchart TD
    A["Input: marks"] --> B{"marks >= 90?"}
    B -- Yes --> C["Print: Grade A"]
    B -- No --> D{"marks >= 75?"}
    D -- Yes --> E["Print: Grade B"]
    D -- No --> F{"marks >= 50?"}
    F -- Yes --> G["Print: Grade C"]
    F -- No --> H["Print: Failed"]
```

> **Senior Dev Tips for `if-elif-else`:**
> - **Order matters!** Always check the **strictest / highest** threshold first (`>= 90` before `>= 75` before `>= 50`). If you wrote `if marks >= 50:` first, a score of `95` would match `>= 50` and wrongly print `Grade C`!
> - **Watch out for invalid inputs (edge cases):** In Ex 5, entering `105` prints `Grade A`, and entering `-10` prints failed. In real programs, guard against impossible values first using `or`:
>   ```python
>   if marks < 0 or marks > 100:
>       print("Invalid marks! Please enter a value between 0 and 100.")
>   elif marks >= 90:
>       print("Grade A")
>   # ...
>   ```
> - **Combining with `and` / `or`:** You can put any logical expression inside `if`, e.g., `if age >= 18 and balance > 20000:`.

---

## 9. Common Beginner Mistakes (Spotted in These Files)

| Mistake / Misconception | What Happens | Better Way |
| --- | --- | --- |
| Forgetting to cast `input()` to `int` or `float` | `"10" + "20"` becomes `"1020"` | Wrap input: `int(input(...))` or `float(input(...))` |
| Naming a variable `sum` | Shadows Python's built-in `sum()` function | Use `total` or `total_marks` |
| Starting a variable name with a digit (`1name`, `2name`) | `SyntaxError` — program won't run | Start with a letter or `_` (`name1`, `name2`) |
| Calling `print` a keyword | Minor terminology mix-up | `print()` is a **built-in function** |
| Thinking `"yes"`/`"no"` are Booleans | They are strings (`str`) | Only `True` and `False` are Booleans (`bool`) |
| Calling `a = 100` "invalid" | Python runs it fine, it's just unclear | Describe it as **valid syntax, poor naming** |
| Confusing `StudentName` with `camelCase` | Terminology mix-up | `StudentName` is `PascalCase`; `studentName` is `camelCase`; use `student_name` (`snake_case`) |
| Using `\` / `\\` for division | Not valid division operators in Python | Use forward slashes: `/` (division) and `//` (floor division) |
| Expecting `10 / 2` to return `int` `5` | Returns `float` `5.0` in Python 3 | Use `10 // 2` for an integer quotient |
| Treating `ceil` as a built-in operator | `NameError` if called directly | `import math` and use `math.ceil(x)` |
| Confusing `=` with `==` | `=` assigns; `==` compares | Use `==` inside comparisons and `if` conditions |
| Using `//` to write comments | `//` is floor division in Python | Always use `#` for comments |
| Forgetting `:` or indentation after `if`/`elif`/`else` | `SyntaxError` or `IndentationError` | End with `:` and indent the block by 4 spaces |
| Wrong order in `if-elif-else` (lowest threshold first) | `95` matches `>= 50` and prints `Grade C` | Put the highest/strictest condition first (`>= 90`) |
| Mixing up `<` and `<=` on boundary values | Exact boundary (e.g. `20000`) lands in the wrong branch | Double-check if the boundary itself should be included |
| Entering text when `int()` / `float()` is expected | `ValueError` crash | Enter digits (later you'll learn `try`/`except` to handle this safely) |

---

## 10. Practice Exercises (Try These Yourself!)

Create a new file (for example, `06_practice.py`) and try solving these using only what you learned above:

1. **Personal Greeting Card**
   Ask the user for their name (`str`), age (`int`), and height (`float`). Print each value along with its data type using `type()`.

2. **Mini Calculator Upgrade**
   Extend [02_Addition.py](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/02_Addition.py) to also calculate and print **multiplication (`*`)**, **division (`/`)**, **floor division (`//`)**, **remainder (`%`)**, and **power (`**`)** using clean variable names (no `sum`).

3. **Age Next Year**
   Ask the user for their current age, convert it properly, and print: `Next year you will be <age + 1> years old.`

4. **Rectangle Area & Perimeter**
   Take `length` and `width` as `float` inputs. Calculate and print:
   - Area = `length * width`
   - Perimeter = `2 * (length + width)`

5. **Fix the Naming Bugs**
   Fix these variable names to follow valid Python rules and `snake_case`:
   - `1student name = "Asha"`
   - `class = "Python"`
   - `TotalMarks = 92`
   - `x = 18` *(assume this stores a user's age)*

6. **Even or Odd Check (Using `%` and `==`)**
   Ask the user for a whole number and print the result of `num % 2 == 0`. (It will print `True` if even, `False` if odd!)

7. **Exam Pass Eligibility (Using `and` / `or`)**
   Ask the user for their marks (`int`) and attendance percentage (`int`).
   - Print `True` if `marks >= 40 and attendance >= 75`.
   - Print `True` if `marks >= 90 or attendance >= 95` (bonus/honors check).

8. **Rounding Practice (`math.ceil`)**
   Import `math`, take a decimal number like `4.1` from the user (`float`), and print `math.ceil(num)`, `math.floor(num)`, and `round(num)`.

9. **Positive, Negative, or Zero (`if-elif-else`)**
   Ask the user for a number (`float`). Print whether it is `"Positive"`, `"Negative"`, or `"Zero"`.

10. **Grade Calculator with Validation (`if-elif-else` + `or`)**
    Upgrade Ex 5 from [05_Conditional.py](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/05_Conditional.py): first check if `marks < 0 or marks > 100` and print `"Invalid marks"`, otherwise print the grade (`A` / `B` / `C` / `Fail`).

11. **Smart Loan Checker (`if-else` + `and`)**
    Ask the user for their `age` (`int`) and bank `balance` (`float`). Approve the loan only if `age >= 21 and balance > 20000`.

---

## 11. Quick Reference Cheat Sheet

```python
# Output & Input
print("Hello", name)
text = input("Prompt: ")             # always str
whole = int(input("Whole num: "))    # converts to int
decimal = float(input("Decimal: "))  # converts to float

# Core Types
x = 10        # int
y = 3.14      # float
s = "Python"  # str
flag = True   # bool (only True or False)

# Inspect & Cast
type(x)       # <class 'int'>
str(x)        # "10"
int("42")     # 42
float("9.5")  # 9.5

# Good Naming
student_name = "Guru"   # snake_case, descriptive, valid
total_marks = 95        # avoids shadowing built-in sum()

# Arithmetic Operators
10 + 3    # 13  (addition)
10 - 3    # 7   (subtraction)
10 * 3    # 30  (multiplication)
10 / 3    # 3.333... (division -> always float)
10 // 3   # 3   (floor division)
10 % 3    # 1   (modulus / remainder)
2 ** 3    # 8   (exponent / power)

# Math Rounding
import math
math.ceil(4.2)   # 5 (round up)
math.floor(4.8)  # 4 (round down)

# Comparison Operators (always return bool)
a == b   # equal to
a != b   # not equal to
a < b    # less than
a > b    # greater than
a <= b   # less than or equal to
a >= b   # greater than or equal to

# Logical Operators
cond1 and cond2   # True only if BOTH are True
cond1 or cond2    # True if AT LEAST ONE is True
not cond1         # flips True <-> False

# Conditional Statements (don't forget `:` and 4-space indent!)
if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
else:
    print("Below Grade B")
```

---

## 12. Looking Ahead: Notes From `python.md`

The file [python.md](file:///Users/I321724/GENERATIVE_AI_MD/01_PYTHON_LEARNING_PV/python.md) contains notes about **more advanced backend/API topics**. Do **not** worry about mastering these yet — revisit them once you are comfortable with variables, data types, conditions (`if`/`else`), loops (`for`/`while`), functions (`def`), and classes.

Here is a quick plain-English preview of each note:

- **`Enum` (Enumeration):** A way to restrict a variable to a fixed set of valid choices instead of any random string. For example, a task's status can only be `"pending"`, `"in_progress"`, or `"completed"`:
  ```python
  from enum import Enum

  class TaskStatus(str, Enum):
      pending = "pending"
      in_progress = "in_progress"
      completed = "completed"
  ```
- **Pydantic:** A popular Python library used in APIs (like FastAPI) to automatically **validate data** sent to and returned by your application (for example, making sure `age` really is an integer).
- **Synchronous vs Asynchronous (`sync` vs `async`):**
  - **Synchronous (sequential):** Task 1 runs and finishes before Task 2 starts. Simple, but waits around during slow steps (like database or network calls).
  - **Asynchronous (concurrent):** When Task 1 has to wait for something slow (like a database response), Python switches to work on Task 2 instead of sitting idle. *(Note: On a single thread, `async` is **concurrent**, not strictly parallel CPU execution.)*
- **Motor:** An asynchronous Python driver for connecting async Python apps (like FastAPI) to **MongoDB** databases.

---

## Suggested Next Steps in Your Python Journey

Once you finish the practice exercises above, learn these topics in order:
1. **Strings & f-strings** (formatting text, slicing, `.upper()`, `.lower()`, `.strip()`)
2. **Collections** (`list`, `tuple`, `dict`, `set`)
3. **Loops** (`for`, `while`)
4. **Functions** (`def`, parameters, `return`)
5. **Error handling** (`try` / `except` — great for handling bad `input()` values!)
6. **Classes & OOP** → then jump right into `Enum`, `Pydantic`, and `async`/`await` from `python.md`!
