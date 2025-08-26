UNITS = [
    "zero","one","two","three","four","five","six","seven","eight","nine",
    "ten","eleven","twelve","thirteen","fourteen","fifteen","sixteen",
    "seventeen","eighteen","nineteen"
]

TENS = [
    "","",  # 0 and 1 are empty because they are covered in UNITS
    "twenty","thirty","forty","fifty","sixty","seventy","eighty","ninety"
]

SCALES = [
    (1_000_000_000, "billion"),
    (10_000_000, "crore"),
    (1_000_000, "million"),
    (100_000, "lakh"),
    (1000, "thousand"),
    (100, "hundred")
]


def number_to_words(n: float) -> str:   
    # Handle negatives
    if n < 0:
        return "minus " + number_to_words(-n)

    # Handle decimals
    if isinstance(n, float) and not n.is_integer():
        int_part = int(n)  # part before decimal
        frac_part = str(n).split(".")[1]  # part after decimal
        # Convert int part and fractional digits separately
        return (
            number_to_words(int_part)
            + " point "
            + " ".join(UNITS[int(digit)] for digit in frac_part)
        )

    # Now handle integers
    n = int(n)  # Safe to cast to int

    # Case A: Numbers below 20 (directly from UNITS)
    if n < 20:
        return UNITS[n]

    # Case B: Numbers between 20–99
    if n < 100:
        tens, below_ten = divmod(n, 10)
        if below_ten == 0:  # exact tens (20, 30, 40, …)
            return TENS[tens]
        else:
            return TENS[tens] + " " + UNITS[below_ten]

    # Case C: Numbers 100 and above
    for scale_val, scale_name in SCALES:
        if n >= scale_val:
            lead, remainder = divmod(n, scale_val)

            # Special case for hundreds: "x hundred y"
            if scale_val == 100:
                if remainder == 0:
                    return number_to_words(lead) + " " + scale_name
                else:
                    return number_to_words(lead) + " " + scale_name + " " + number_to_words(remainder)

            # For bigger scales (thousand, lakh, million, etc.)
            else:
                if remainder == 0:
                    return number_to_words(lead) + " " + scale_name
                else:
                    return number_to_words(lead) + " " + scale_name + " " + number_to_words(remainder)
    return ""

print("                  Number to Word Converter                  ")
print("------------------------------------------------------------")

user_num = input("\nEnter a number: ")

try:
    num = float(user_num) if "." in user_num else int(user_num)
    words = number_to_words(num)
    print("In words:", words)

except Exception as e:
    print("Error:", e)
