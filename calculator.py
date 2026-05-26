import math

def scientific_calculator():
    # 1. Define a restricted dictionary of safe mathematical functions and constants
    safe_math_env = {
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "asin": math.asin,
        "acos": math.acos,
        "atan": math.atan,
        "rad": math.radians,    # Converts degrees to radians
        "deg": math.degrees,    # Converts radians to degrees
        "sqrt": math.sqrt,
        "log": math.log,        # Natural logarithm (base e)
        "log10": math.log10,    # Base 10 logarithm
        "pi": math.pi,
        "e": math.e,
        "abs": abs
    }

    print("--- Python Scientific Calculator ---")
    print("Basic Operations: +, -, *, /, ** (for exponents)")
    print("Constants: pi, e")
    print("Functions: sin(x), cos(x), tan(x), rad(x), deg(x), sqrt(x), log(x), log10(x)")
    print("Note: Trigonometric functions expect radians. Use rad() to convert degrees.\n")
    print("Type 'quit' or 'exit' to close the calculator.\n")

    # 2. Start the continuous calculation loop
    while True:
        expression = input("Calculate >> ")

        # Exit condition
        if expression.lower() in ['quit', 'exit']:
            print("Exiting calculator. Goodbye!")
            break
        
        # Skip empty inputs
        if not expression.strip():
            continue

        try:
            # 3. Evaluate the expression safely
            # We pass {"__builtins__": None} to prevent the execution of arbitrary/malicious Python code
            # We pass `safe_math_env` to allow only our specific math functions
            result = eval(expression, {"__builtins__": None}, safe_math_env)
            
            # Format the output to handle floating point quirks (optional but clean)
            if isinstance(result, float) and result.is_integer():
                result = int(result)
                
            print(f"Result: {result}\n")
            
        except ZeroDivisionError:
            print("Error: Division by zero is undefined.\n")
        except NameError as e:
            print(f"Error: Unknown function or constant used. ({e})\n")
        except Exception:
            print("Error: Invalid mathematical expression. Please check your syntax.\n")

# Run the calculator
if __name__ == "__main__":
    scientific_calculator()