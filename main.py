from calculator import add
from input import get_input


def main():
    while True:
        num1, num2 = get_input()
        result = add(num1, num2)
        print("The answer is", result)

        answer = input("Do you want to continue? (y/n): ")

        if answer == "n":
            print("Thank you!")
            break


if __name__ == "__main__":
    main()