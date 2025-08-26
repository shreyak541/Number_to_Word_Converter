# Number to Word Converter

This Python script converts **any number into its English word representation**, including decimals and negatives.

---

## What Is a Number to Word Converter?

A number to word converter translates numerical values into **readable English words**.  
It can handle integers, decimals, large numbers (thousand, lakh, million, billion), and negative numbers.

---

## How It Works

1. Prompts you to enter a number.  
2. Detects if the number is negative and adds "minus" if needed.  
3. Splits decimal numbers into integer and fractional parts.  
4. Converts each part into words using predefined lists:  
   - `UNITS` for numbers 0–19  
   - `TENS` for multiples of ten  
   - `SCALES` for hundreds, thousands, lakhs, millions, billions  
5. Joins all parts and prints the final word representation.

---

## How to Run

Save the file as `number_to_word_converter.py` and run it:

```bash
python number_to_word_converter.py
