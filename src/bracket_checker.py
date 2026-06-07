from dataclasses import dataclass

@dataclass
class CheckResult:
    text: str
    is_valid: bool
    balance_message: str

def get_balance_message(text):
    open_brackets = "([{"
    close_brackets = ")]}"
    open_count = 0
    close_count = 0
    for symbol in text:
        if symbol in open_brackets:
            open_count += 1
        elif symbol in close_brackets:
            close_count += 1
    if open_count > close_count:
        return "открывающих скобок больше"
    if close_count > open_count:
        return "закрывающих скобок больше"
    return "открывающих и закрывающих скобок поровну"

def check_brackets(text):
    brackets = {
        "(": ")",
        "[": "]",
        "{": "}"
    }
    open_brackets = set(brackets.keys())
    close_brackets = set(brackets.values())
    stack = []
    for symbol in text:
        if symbol in open_brackets:
            stack.append(symbol)
        elif symbol in close_brackets:
            if not stack:
                return CheckResult(
                    text=text,
                    is_valid=False,
                    balance_message=get_balance_message(text)
                )
            last_open = stack.pop()
            if brackets[last_open] != symbol:
                return CheckResult(
                    text=text,
                    is_valid=False,
                    balance_message=get_balance_message(text)
                )
    return CheckResult(
        text=text,
        is_valid=len(stack) == 0,
        balance_message=get_balance_message(text)
    )

def print_result(result):
    status = "true" if result.is_valid else "false"
    print(f"{result.text} -> {status}")
    print(result.balance_message)