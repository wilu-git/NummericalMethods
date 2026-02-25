"""
Bisection Method Service
Handles the business logic for the bisection method
"""

import math
import numpy as np
from typing import List, Tuple, Callable


def create_function(expr: str) -> Callable:
    """
    Create a Python function from a mathematical expression string.
    
    Args:
        expr: Mathematical expression as string (e.g., "x^3 - 5*x + 1")
        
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


def bisection(function: Callable, left_bound: float, right_bound: float, 
              tolerance: float, max_iterations: int) -> List[List]:
    """
    Bisection method for finding roots of a function.
    
    Args:
        function: The function to find the root of
        left_bound: Left boundary of interval (a)
        right_bound: Right boundary of interval (b)
        tolerance: Desired tolerance
        max_iterations: Maximum number of iterations
        
    Returns:
        List of iteration results, each containing:
        [iteration, a, b, c, f(a), f(b), f(c)]
        
    Raises:
        ValueError: If the interval doesn't contain a sign change
    """
    results = []
    
    # Check initial conditions
    f_left = function(left_bound)
    f_right = function(right_bound)
    
    if f_left * f_right > 0:
        raise ValueError("Function values at boundaries must have opposite signs")
    
    for i in range(max_iterations):
        # Calculate midpoint
        midpoint = (left_bound + right_bound) / 2
        f_left = function(left_bound)
        f_right = function(right_bound)
        f_middle = function(midpoint)
        
        # Store results
        results.append([i, left_bound, right_bound, midpoint, f_left, f_right, f_middle])
        
        # Check if root is found
        if f_middle == 0:
            break
        
        # Check convergence
        if abs(f_middle) < tolerance or abs(right_bound - left_bound) < tolerance:
            break
        
        # Update bounds
        if f_middle * f_left < 0:
            right_bound = midpoint
        else:
            left_bound = midpoint
    
    return results


def solve_bisection(function_expr: str, left_bound: float, right_bound: float,
                   tolerance: float, iterations: int) -> List[List]:
    """
    Service function to solve using bisection method.
    
    Args:
        function_expr: Mathematical expression as string
        left_bound: Left boundary
        right_bound: Right boundary
        tolerance: Tolerance value
        iterations: Maximum iterations
        
    Returns:
        List of iteration results
    """
    try:
        # Create function from expression
        func = create_function(function_expr)
        
        # Validate inputs
        if left_bound >= right_bound:
            raise ValueError("Left bound must be less than right bound")
        
        if iterations < 1:
            raise ValueError("Iterations must be at least 1")
        
        if tolerance <= 0:
            raise ValueError("Tolerance must be positive")
        
        # Solve using bisection method
        results = bisection(func, left_bound, right_bound, tolerance, iterations)
        
        if not results:
            raise ValueError("No results obtained from bisection method")
        
        return results
        
    except Exception as e:
        raise Exception(f"Bisection method error: {str(e)}")
