# This script implements binary to decimal conversion.
def bin_to_dec(n, v_num) -> int:
    """Convert binary number (string) to decimal."""
    # Handle baseline cases
    # check if it not an integer
    if isinstance(n, int):
        raise ValueError("Input must be a string representing a binary number.")
    # check if character in n is not 0 or 1
    if not all(char in "01" for char in n):
        raise ValueError("Input is not a binary number.")
    if len(n) > v_num:
        raise ValueError("Binary string must not be longer than 8 digits.")
    # Initialize variables
    base = 2
    result = 0
    # enumerate through the bits and calculate the decimal value 
    for i, elem in enumerate(n[::-1]):
        result += int(elem) * (base**i)
    return result


if __name__ == "__main__":
    # Get user input
    string_input = input("Enter a binary number: ")
    v_num = input("Enter the maximum number of bits: ")
    print(f"Decimal of {string_input} base 2 is {bin_to_dec(string_input, v_num=int(v_num))}")
    