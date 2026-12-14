import sys


def main():
    """Run the character counting program."""
    try:
        upper_case = 0
        lower_case = 0
        digits = 0
        punctuation = 0
        spaces = 0

        if len(sys.argv) > 2:
            raise AssertionError("Too many arguments")
        elif len(sys.argv) < 2 or sys.argv[1] == "":
            print("What is the text to count?")
            text = sys.stdin.readline()
        else:
            text = sys.argv[1]

        for char in text:
            if char.isupper():
                upper_case += 1
            elif char.islower():
                lower_case += 1
            elif char.isdigit():
                digits += 1
            elif char in "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~":
                punctuation += 1
            elif char.isspace():
                spaces += 1

        print(f"The text contains {len(text)} characters:")
        print(f"{upper_case} upper letters")
        print(f"{lower_case} lower letters")
        print(f"{punctuation} punctuation marks")
        print(f"{spaces} spaces")
        print(f"{digits} digits")

    except AssertionError as e:
        print(f"AssertionError: {e}")
    except KeyboardInterrupt:
        print("\nInput interrupted.")


# main guard
if __name__ == "__main__":
    main()
