"""
    Programming Class 3: preparation task 2b
    Use the command in task 2a and run the program.
    The program keep running until the user enters an empty string.
    Think about how server works, it keeps running until the server is shut down.
    Author: Man Hou
"""

def main():
    name = input("Enter a name: ")
    while name is not None and name != "":
        print(f"Hello, {name}!")
        name = input("Enter a name: ")


if __name__ == "__main__":
    main()
