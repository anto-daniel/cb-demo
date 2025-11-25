def greet(name):
    """
    A simple greeting function.
    
    Args:
        name: The name of the person to greet
        
    Returns:
        A greeting message
    """
    return f"Hello, {name}! Welcome to cb-demo."


def main():
    message = greet("World")
    print(message)


if __name__ == "__main__":
    main()
