import math
def scientific_calculator():
    safe_math_env = {
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "asin": math.asin,
        "acos": math.acos,
        "atan": math.atan,
        "rad": math.radians,    
        "deg": math.degrees,    
        "sqrt": math.sqrt,
        "log": math.log,        
        "log10": math.log10,    
        "pi": math.pi,
        "e": math.e,
        "abs": abs
    }
    print("Python Scientific Calculator")
    print("Basic Operations: +, -, *, /, ** (for exponents)")
    print("Constants: pi, e")
    print("Functions: sin(x), cos(x), tan(x), rad(x), deg(x), sqrt(x), log(x), log10(x)")
    print("Use rad() to convert degrees.\n")
    print("Type 'quit' or 'exit' to close the calculator.\n")

    while True:
        expression = input("Calculate >> ")

        if expression.lower() in ['quit', 'exit']:
            print("Exiting calculator. Goodbye!")
            break
        
        if not expression.strip():
            continue

        try:
            result = eval(expression, {"__builtins__": None}, safe_math_env)
                        if isinstance(result, float) and result.is_integer():
                result = int(result)
                
            print(f"Result: {result}\n")
            
        except ZeroDivisionError:
            print("Error: Division by zero is undefined.\n")
        except NameError as e:
            print(f"Error: ({e})\n")
        except Exception:
            print("Error: Invalid mathematical expression.\n")

if __name__ == "__main__":
    scientific_calculator()
