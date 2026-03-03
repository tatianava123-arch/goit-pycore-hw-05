import re
from typing import Callable, Generator, Dict, List, Tuple


# Task 1
def caching_fibonacci() -> Callable[[int], int]:
    cache: Dict[int, int] = {}

    def fibonacci(n: int) -> int:
        if n <= 0:
            return 0
        if n == 1:
            return 1
        if n in cache:
            return cache[n]

        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci


# Task 2
def generator_numbers(text: str) -> Generator[float, None, None]:

    pattern = r"(?<=\s)\d+\.\d+(?=\s)"
    prepared_text = f" {text} "
    for match in re.finditer(pattern, prepared_text):
        yield float(match.group())


def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:

    return round(sum(func(text)), 2)


# Task 4
def input_error(func: Callable) -> Callable:
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "Contact not found."
        except IndexError:
            return "Enter the argument for the command."
    return inner


def parse_input(user_input: str) -> Tuple[str, List[str]]:
    parts = user_input.strip().split()
    if not parts:
        return "", []
    command = parts[0].lower()
    args = parts[1:]
    return command, args


@input_error
def add_contact(args: List[str], contacts: Dict[str, str]) -> str:

    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args: List[str], contacts: Dict[str, str]) -> str:
    name, phone = args
    if name not in contacts:

        raise KeyError
    contacts[name] = phone
    return "Contact updated."


@input_error
def get_phone(args: List[str], contacts: Dict[str, str]) -> str:

    name = args[0]
    return contacts[name]



@input_error
def show_all(contacts: Dict[str, str]) -> str:
    if not contacts:
        return "Contact list is empty."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main() -> None:
    contacts: Dict[str, str] = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ").strip()
        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(get_phone(args, contacts))
        elif command == "all":

            print(show_all(contacts))
        elif not command:
            continue
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()