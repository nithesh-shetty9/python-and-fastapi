# Day 8 – Python Functions (Quick README)

## 1. Defining and Calling Functions

```python
def greet():
    print("Hello!")

greet()
```

- `def` defines a function.
- Defining a function does not execute it; calling it does.

## 2. Parameters vs Arguments

```python
def add(a, b):       # a and b are parameters
    return a + b

result = add(10, 20) # 10 and 20 are arguments
```

## 3. `return` vs `print()`

```python
def add(a, b):
    print(a + b)  # Displays the result

def add_return(a, b):
    return a + b # Sends the result back

x = add_return(10, 20)
print(x * 2)  # 60
```

- `print()` displays a value.
- `return` sends a value back to the caller and ends that function call.
- A function without an explicit return returns `None`.

## 4. Multiple Return Values

```python
def calculate(a, b):
    return a + b, a - b

addition, subtraction = calculate(10, 5)
```

Python packs multiple returned values into a tuple.

## 5. Argument Types

### Positional arguments
```python
def student(name, age):
    print(name, age)

student("Rahul", 21)
```

### Keyword arguments
```python
student(age=21, name="Rahul")
```

### Default arguments
```python
def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Rahul")
```

Parameters with defaults must follow parameters without defaults.

## 6. `*args`

Collects any number of extra positional arguments into a tuple.

```python
def total(*args):
    return sum(args)

print(total(10, 20, 30))  # 60
```

## 7. `**kwargs`

Collects extra keyword arguments into a dictionary.

```python
def show_details(**kwargs):
    for key, value in kwargs.items():
        print(key, value)

show_details(name="Rahul", age=21)
```

| Feature | `*args` | `**kwargs` |
|---|---|---|
| Collects | Positional arguments | Keyword arguments |
| Result | Tuple | Dictionary |

The names `args` and `kwargs` are conventions; the `*` and `**` are what matter.

## 8. Variable Scope

### Local variable
```python
def greet():
    message = "Hello"
    print(message)
```

`message` is local to the function.

### Global variable
```python
count = 10

def show():
    print(count)  # Reads global variable
```

### Modify a global variable
```python
count = 10

def update():
    global count
    count = 20

update()
print(count)  # 20
```

Use `global` only when you actually need to reassign a global variable.

## 9. Lambda Functions

Small anonymous functions containing one expression.

```python
square = lambda n: n * n
print(square(5))  # 25

add = lambda a, b: a + b
```

### Lambda with sorting
```python
students = [("Rahul", 85), ("Aman", 95), ("John", 75)]

result = sorted(students, key=lambda item: item[1])
```

`item[1]` selects the marks used for sorting.

## 10. Recursion

A function calling itself.

```python
def factorial(n):
    if n <= 1:       # Base case
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # 120
```

Every recursive solution needs:
- A base case to stop recursion.
- A recursive case that moves toward the base case.

## 11. Day 8 Practice Problems

1. Function to check even or odd.
2. Function to return the largest of three numbers.
3. Function to calculate factorial.
4. Function to check whether a number is prime.
5. Function to return the sum of a list.
6. Use `*args` to calculate an average.
7. Use `**kwargs` to display student details.
8. Use lambda to square a number.
9. Sort tuples by their second element using lambda.
10. Recursively calculate the sum of the first N natural numbers.

## Common Mistakes to Avoid

- Using `print()` when the caller needs a returned value.
- Forgetting to call a function after defining it.
- Forgetting a base case in recursion.
- Putting a required parameter after a default parameter.
- Confusing `*args` (tuple) with `**kwargs` (dictionary).
- Assuming a local variable can be accessed outside its function.

## Quick Revision

```python
def function_name(parameters):
    return result

def positional(*args):
    pass

def keyword(**kwargs):
    pass

square = lambda x: x * x
```

**Day 8 focus:** Functions, parameters, arguments, return values, defaults, `*args`, `**kwargs`, scope, lambda and recursion.
