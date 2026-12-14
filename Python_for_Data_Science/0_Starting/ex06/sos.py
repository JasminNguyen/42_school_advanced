import sys


def convert_into_morse_code(text: str) -> str:
    """Convert a string into morse code"""

    result = ""

    morse = {
        "A": ".-",
        "B": "-...",
        "C": "-.-.",
        "D": "-..",
        "E": ".",
        "F": "..-.",
        "G": "--.",
        "H": "....",
        "I": "..",
        "J": ".---",
        "K": "-.-",
        "L": ".-..",
        "M": "--",
        "N": "-.",
        "O": "---",
        "P": ".--.",
        "Q": "--.-",
        "R": ".-.",
        "S": "...",
        "T": "-",
        "U": "..-",
        "V": "...-",
        "W": ".--",
        "X": "-..-",
        "Y": "-.--",
        "Z": "--..",
        "0": "-----",
        "1": ".----",
        "2": "..---",
        "3": "...--",
        "4": "....-",
        "5": ".....",
        "6": "-....",
        "7": "--...",
        "8": "---..",
        "9": "----.",
        " ": "/"
    }

    text_converted = text.upper()
    for char in text_converted:
        if char not in morse:
            raise AssertionError("the arguments are bad")
        result += morse[char] + " "

    return result.rstrip()


def main():
    """Handle arguments and display morse code"""
    try:
        if len(sys.argv) != 2:
            raise AssertionError("the arguments are bad")
        print(convert_into_morse_code(sys.argv[1]))

    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
