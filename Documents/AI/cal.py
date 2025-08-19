# Import necessary libraries
from sympy import symbols, Eq, solve
import speech_recognition as sr

# Basic arithmetic operations
def basic_operations(operator, num1, num2):
    try:
        if operator in ["add", "+"]:
            return num1 + num2
        elif operator in ["subtract", "-"]:
            return num1 - num2
        elif operator in ["multiply", "*"]:
            return num1 * num2
        elif operator in ["divide", "/"]:
            if num2 == 0:
                return "Error: Division by zero!"
            return num1 / num2
        else:
            return "Invalid operator!"
    except Exception as e:
        return f"Error: {str(e)}"

# Step-by-step solution for equations
def step_by_step_solution(equation):
    try:
        x = symbols('x')  # Define the variable
        steps = []
        steps.append(f"Starting Equation: {equation}")
        solution = solve(equation, x)
        steps.append(f"Solution: {solution}")
        return steps, solution
    except Exception as e:
        return [f"Error: Unable to solve the equation. {str(e)}"], None

# Voice input for user queries (optional)
def voice_input():
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            print("Speak your query:")
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=15)
            print("Processing...")
            query = recognizer.recognize_google(audio)
            print("You said:", query)
            return query
    except sr.UnknownValueError:
        return "Error: Could not understand the audio."
    except sr.RequestError as e:
        return f"Error: Could not reach the recognition service. Details: {e}"
    except Exception as e:
        return f"Error: {str(e)}"

# Process user query
def process_query(query):
    try:
        query = query.lower()

        # Handle equation solving
        if "solve" in query:
            equation = query.split("solve")[1].strip()
            x = symbols('x')
            if "=" in equation:
                lhs, rhs = equation.split("=")
                eq = Eq(eval(lhs), eval(rhs))
            else:
                eq = Eq(eval(equation), 0)
            steps, solution = step_by_step_solution(eq)
            return steps, solution

        # Extract numbers and operation
        words = query.split()
        nums = [float(word) for word in words if word.replace('.', '', 1).isdigit()]
        
        if any(op in query for op in ["add", "plus", "+"]):
            return basic_operations("add", nums[0], nums[1])
        elif any(op in query for op in ["subtract", "minus", "-"]):
            return basic_operations("subtract", nums[0], nums[1])
        elif any(op in query for op in ["multiply", "times", "*"]):
            return basic_operations("multiply", nums[0], nums[1])
        elif any(op in query for op in ["divide", "by", "/"]):
            return basic_operations("divide", nums[0], nums[1])
        else:
            return "Invalid query! Please use 'add', 'subtract', 'multiply', 'divide', or 'solve'."
    except ValueError:
        return "Error: Unable to extract numbers. Please check your input!"
    except Exception as e:
        return f"Error: {str(e)}"

# Main function
def main():
    print("🧮 Welcome to the AI Calculator!")
    print("Examples you can try:")
    print("- Add 5 and 3")
    print("- Subtract 10 from 4")
    print("- Multiply 7 by 6")
    print("- Divide 15 by 3")
    print("- Solve 2*x + 5 = 15")
    print("- Solve x**2 - 4*x + 4 = 0")

    mode = input("Choose input mode (type/voice): ").strip().lower()

    if mode == "voice":
        query = voice_input()
        if query.startswith("Error"):
            print(query)
            query = input("Fallback to text. Enter your query: ")
    else:
        query = input("Enter your query: ")

    result = process_query(query)

    if isinstance(result, tuple):  # For equations
        print("\nSteps:")
        for step in result[0]:
            print(step)
        print("Final Solution:", result[1])
    else:
        print("Result:", result)

# Run the application
if __name__ == "__main__":
    main()
