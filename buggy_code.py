def divide_numbers(a, b):
    # This will cause a ZeroDivisionError if b is 0
    return a / b

def main():
    result = divide_numbers(10, 0)
    print("Result is: " + result) # This will also cause a TypeError (concatenating string and int)

if __name__ == "__main__":
    main()
