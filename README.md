# Python Learning Examples

A collection of beginner-friendly Python examples covering strings and object-oriented programming (OOP).

## Repository Structure

| File | Topic |
|---|---|
| `Strings/1.Immutable.py` | Immutable values and variable reassignment |
| `Strings/2.StringFunctions.py` | Common string operations |
| `Strings/3.ListVsString.py` | Differences between lists and strings |
| `Strings/4.ExcapeCharacters.py` | Escape characters in Python strings |
| `Strings/5.StringComparison.py` | Comparing string values |
| `Strings/6.OOPS.py` | Classes, objects, encapsulation, mutability, and methods |
| `Strings/random.py` | Additional Python practice |

## Bank Account OOP Example

`Strings/6.OOPS.py` defines a `BankAccount` class. It demonstrates:

- **Constructors:** `__init__` initializes each account
- **Instance variables:** `_owner` and `_balance` store account state
- **Encapsulation:** `_balance` is kept private by convention
- **Getters and setters:** `get_balance()` and `set_owner()` provide controlled access
- **Methods:** `deposit()`, `withdraw()`, and `__str__()` add account behavior
- **Mutability:** Aliasing means multiple variables can refer to the same account
- **Object parameters:** Functions can modify the object passed to them
- **Module entry point:** Code inside `if __name__ == "__main__"` runs only when the file is executed directly

## Example

```python
my_acc = BankAccount("Maya", 100.0)
my_acc.deposit(50.0)
print(my_acc)
# BankAccount(Owner: Maya, Balance: $150.00)
```

## Running the Examples

Python 3 is required.

From the repository root in Windows PowerShell, run:

```powershell
python .\Strings\6.OOPS.py
```

Run another example by replacing the file name:

```powershell
python .\Strings\2.StringFunctions.py
```
