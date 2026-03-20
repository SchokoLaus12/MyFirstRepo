def greet_user(name: str) -> str:
    return f"Hello, {name}!"

if __name__ == "__main__":
    user_name = input("Please enter your name: ")
    print(greet_user(user_name))