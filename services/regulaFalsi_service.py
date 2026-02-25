"""
Regula Falsi (False Position) Method Service
Handles the business logic for the regula falsi method
"""

import math
from typing import List, Callable


def create_function(expr: str) -> Callable:
    """
    Create a Python function from a mathematical expression string.
    
    Args:
        expr: Mathematical expression as string (e.g., "x^3 - x - 2")
        
    Returns:
        A callable function that takes x as parameter
        
    Raises:
        SyntaxError: If the expression is invalid
    """
    # Replace mathematical notation with Python math functions
    expression = expr.replace('^', '**')
    
    # Create a safe namespace with math functions
    safe_dict = {
        'sqrt': math.sqrt,
        'sin': math.sin,
        'cos': math.cos,
        'tan': math.tan,
        'log': math.log10,
        'ln': math.log,
        'exp': math.exp,
        'abs': abs,
        'pi': math.pi,
        'e': math.e,
        '__builtins__': {}
    }
    
    try:
        # Create the function
        func = lambda x: eval(expression, {"__builtins__": {}}, {'x': x, **safe_dict})
        return func
    except Exception as e:
        raise SyntaxError(f"Invalid expression: {expr}. Error: {str(e)}")


def regula_falsi(function: Callable, a: float, b: float, 
                 max_iterations: int) -> List[List]:
    """
    Regula Falsi (False Position) method for finding roots of a function.
    
    Args:
        function: The function to find the root of
        a: First boundary point
        b: Second boundary point
        max_iterations: Maximum number of iterations
        
    Returns:
        List of iteration results, each containing:
        [iteration, a, b, c, f(a), f(b), f(c)]
        
    Raises:
        ValueError: If the interval doesn't contain a sign change
    """
    results = []
    
    # Check initial conditions
    f_a = function(a)
    f_b = function(b)
    
    if f_a * f_b > 0:
        raise ValueError("Function values at boundaries must have opposite signs")
    
    for i in range(max_iterations):
        # Regula Falsi formula: c = a - f(a) * (b - a) / (f(b) - f(a))
        f_a = function(a)
        f_b = function(b)
        
        # Avoid division by zero
        if f_b == f_a:
            raise ValueError("Function derivative appears to be zero")
        
        c = a - (f_a * (b - a)) / (f_b - f_a)
        f_c = function(c)
        
        # Round values for precision
        a_rounded = round(a, 6)
        b_rounded = round(b, 6)
        c_rounded = round(c, 6)
        f_a_rounded = round(f_a, 6)
        f_b_rounded = round(f_b, 6)
        f_c_rounded = round(f_c, 6)
        
        # Store results
        results.append([i + 1, a_rounded, b_rounded, c_rounded, 
                       f_a_rounded, f_b_rounded, f_c_rounded])
        
        # Check if root is found
        if f_c == 0:
            break
        
        # Update bounds based on sign change
        if f_c * f_a < 0:
            b = c
        else:
            a = c
    
    return results


def solve_regula_falsi(function_expr: str, a: float, b: float,
                      iterations: int) -> List[List]:
    """
    Service function to solve using regula falsi method.
    
    Args:
        function_expr: Mathematical expression as string
        a: First boundary point
        b: Second boundary point
        iterations: Number of iterations
        
    Returns:
        List of iteration results
    """
    try:
        # Create function from expression
        func = create_function(function_expr)
        
        # Validate inputs
        if a >= b:
            raise ValueError("Point a must be less than point b")
        
        if iterations < 1:
            raise ValueError("Iterations must be at least 1")
        
        # Solve using regula falsi method
        results = regula_falsi(func, a, b, iterations)
        
        if not results:
            raise ValueError("No results obtained from regula falsi method")
        
        return results
        
    except Exception as e:
        raise Exception(f"Regula Falsi method error: {str(e)}")
