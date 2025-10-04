# Bin2Dec (Binary to Decimal Converter)

## Description

This is a simple Python program that converts a binary number (entered as a string) into its decimal equivalent.
It includes input validation to ensure that the user enters only valid binary digits (0 and 1) and restricts the length of the binary string based on a user-defined maximum number of bits.

## Features

Validates that the input is a binary string.

Restricts binary string length based on user input.

Converts binary to decimal using base-2 positional values.

Raises errors for invalid inputs (non-binary values or exceeding length).

How It Works

User enters a binary number.

User specifies the maximum number of bits allowed.

The program validates the input and performs the conversion.

The decimal value is printed to the console.

### Usage
Run the script:
python bin2dec.py

Example Run:
Enter a binary number: 11011
Enter the maximum number of bits: 5
Decimal of 11011 base 2 is 27

Invalid Input Example:
Enter a binary number: 1234
ValueError: Input is not a binary number.

#### Code Example
def bin_to_dec(n, v_num) -> int:
    """Convert binary number (string) to decimal."""
    if isinstance(n, int):
        raise ValueError("Input must be a string representing a binary number.")
    if not all(char in "01" for char in n):
        raise ValueError("Input is not a binary number.")
    if len(n) > v_num:
        raise ValueError("Binary string must not be longer than allowed bits.")
    
    base = 2
    result = 0
    for i, elem in enumerate(n[::-1]):
        result += int(elem) * (base**i)
    return result

Author

[Sunday P. Afolabi](https://github.com/Lecon-a)