
from typing import Literal
import math
from math import *


def compute_operation_numbers_op(
    number_1: float,
    number_2: float,
    operation_str: Literal['+', '-', '*', '/', '**', 'sqrt', 'log_base']
) -> float:
    """
    Performs a mathematical operation on two numbers.
    Supported operations: '+', '-', '*', '/', '**', 'sqrt', 'log_base'.
    """
    
    try:
        if operation_str == 'sqrt':
            res = math.sqrt(number_1)
        elif operation_str == 'log_base':
            res = math.log(number_1, number_2)
        else:
            res = eval(f"{number_1} {operation_str} {number_2}")
        print(f"{operation_str}: {res}")
        return float(res)
    
    except Exception as e:
        print(f"EXCEPTION:\n{e}")
        return 0.0
    



def compute_operation_opstr(
    operation_str:str
) -> float :
    """
    Evaluates a mathematical operation given as a string and returns the result as a float.
    Args:
        operation_str (str): A string representing a mathematical operation (e.g., "2 + 3 * 4").
    Returns:
        float: The result of evaluating the operation. Returns 0.0 if an exception occurs.
    Prints:
        The operation string and its result, or an exception message if evaluation fails.
    Example:
        compute_operation_opstr("2 + 3 * 4")  # Returns 14.0
        compute_operation_opstr("math.sqrt(16)")  # Returns 4.0
    """

    try:
        print(f"Evaluating: {operation_str}  ->  ", end="")
        res = float(  eval(operation_str)  )
        print(f"Obtained: {res}")
        return res
    
    except Exception as e:
        print(f"\nEXCEPTION:\n{e}")
        return -0.0