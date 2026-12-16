import sys


def filter_string(text: str, number: int) -> list:
    """ Pick the right words from the input string """

    # without lambda, my approach
    # result = []
    # words= text.split()

    # for word in words:
    # if len(word) > number:
    # result.append(word)
    # return result

    words = text.split()
    # filter(function, what to filter)
    # returns iterator whose vals are not stored in mem, but on demand
    # lambda <parameter>: <expression to evaluate> return bool here
    result_iterator = filter(lambda word: len(word) > number, words)
    # list comprehension, example: [i*i for i in numbers]
    result = [word for word in result_iterator]
    return result


def main():
    """ Check arguments and display result"""
    try:
        if len(sys.argv) != 3:
            raise AssertionError("the arguments are bad")

        # ValueError will be raised inside int() if it fails
        number = int(sys.argv[2])
        text = sys.argv[1]

        # check for valid string
        for char in text:
            if not (char.isalnum() or char == " "):
                raise AssertionError("the arguments are bad")

        print(filter_string(text, number))

    except (AssertionError, ValueError):
        print("AssertionError: the arguments are bad")


if __name__ == "__main__":
    main()
