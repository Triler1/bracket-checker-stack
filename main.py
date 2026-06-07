from src.bracket_checker import check_brackets, print_result

def main():
    examples = [
        "()[]{}",
        "([)]",
        "((())",
        "())",
        "{[]}",
    ]

    for text in examples:
        result = check_brackets(text)
        print_result(result)
        print()

if __name__ == "__main__":
    main()