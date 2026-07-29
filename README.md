# Discount Function — freeCodeCamp Activity

This repository contains a small exercise implementation for the freeCodeCamp activity: a helper function to apply a percentage discount to a price.

**Usage**

Run the script directly to see a demonstration:

```bash
python discount.py
```

Or import the function from `discount.py`:

```python
from discount import apply_discount

final_price = apply_discount(100, 20)  # -> 80
```

**Function**: `apply_discount(price, discount)`

- `price` — int or float, must be greater than 0.
- `discount` — int or float, percentage between 0 and 100 (inclusive).

The function returns the final price after applying the percentage discount. If inputs are invalid, it returns a string describing the error. Example error messages:

- The price should be a number
- The discount should be a number
- The price should be greater than 0
- The discount should be between 0 and 100

**Examples**

```py
apply_discount(50, 10)    # -> 45.0
apply_discount(100, 0)    # -> 100.0
apply_discount(100, 100)  # -> 0.0
apply_discount(-5, 10)    # -> "The price should be greater than 0"
apply_discount(100, 200)  # -> "The discount should be between 0 and 100"
```

**Notes & Suggestions**

- This is a simple learning exercise for input validation and basic arithmetic.
- Currently `discount.py` prints the result when executed; to use it as an importable module, consider adding an `if __name__ == '__main__':` guard around any demo code in `discount.py`.
- For production code, prefer raising exceptions on invalid input instead of returning error strings so callers can handle errors programmatically.

If you want, I can update `discount.py` to add the `__main__` guard and a small set of unit tests.

