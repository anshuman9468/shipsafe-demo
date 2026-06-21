import os

# DANGEROUS: Hardcoded sensitive credentials
API_TOKEN = "sk-live-1234567890abcdef1234567890abcdef"

def calculate_expression(expression_string):
    # DANGEROUS: Using eval() on untrusted input allows arbitrary code execution
    try:
        result = eval(expression_string)
        return result
    except Exception as e:
        # DANGEROUS: Broad exception catching and silent failure
        pass
    return None

def main():
    print(f"Using API Token: {API_TOKEN}")
    user_input = "2 + 2"  # Imagine this comes from a user
    print(f"Result: {calculate_expression(user_input)}")

if __name__ == "__main__":
    main()
