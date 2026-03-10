*This project has been created as part of the 42 curriculum by morizk.*

# PM02 - Garden Guardian: Exception Handling in Python

## Description

This project introduces **exception handling** in Python through the lens of a smart agriculture monitoring system called **Garden Guardian**. The goal is to learn how to write resilient, fault-tolerant programs that handle real-world errors gracefully  without crashing.

Each exercise targets a specific error handling concept, building progressively from basic `try/except` usage to a full garden management system that integrates all learned techniques.

| Exercise | File | Concept |
|---|---|---|
| ex0 | `ft_first_exception.py` | Basic `try/except`, converting user input |
| ex1 | `ft_different_errors.py` | Multiple built-in exception types |
| ex2 | `ft_custom_errors.py` | Custom exception classes and inheritance |
| ex3 | `ft_finally_block.py` | `finally` for guaranteed cleanup |
| ex4 | `ft_raise_errors.py` | Raising exceptions with `raise` |
| ex5 | `ft_garden_management.py` | Full integration of all techniques |

## Instructions

### Requirements

- Python 3.10 or higher
- No external dependencies

### Running an exercise

Each exercise is a standalone script. Run any of them directly:

```bash
python3 ex0/ft_first_exception.py
python3 ex1/ft_different_errors.py
python3 ex2/ft_custom_errors.py
python3 ex3/ft_finally_block.py
python3 ex4/ft_raise_errors.py
python3 ex5/ft_garden_management.py
```

### Linting

The code follows [flake8](https://flake8.pycqa.org/) standards. To verify:

```bash
flake8 ex0/ ex1/ ex2/ ex3/ ex4/ ex5/
```

## Resources

### Documentation

- [Python Built-in Exceptions](https://docs.python.org/3/library/exceptions.html)  official reference for all built-in exception types
- [Python Errors and Exceptions Tutorial](https://docs.python.org/3/tutorial/errors.html)  covers `try`, `except`, `else`, `finally`, and `raise`
- [PEP 8  Style Guide for Python Code](https://peps.python.org/pep-0008/)  code style standard enforced by flake8
- [Real Python  Python Exceptions](https://realpython.com/python-exceptions/)  practical guide with examples

### AI Usage

Claude (Anthropic) was used during this project for the following task:

- **UNDERSTANDING AND BRIEFING**: Claude was used to fully grasp the pure essence of the project's subject using briefings.

<span style="color:pink">
The code was <color style="color:red">NOT</color> implemented by the AI, every line of code belongs to me.
</span>