#!/usr/bin/env python
# -*- coding: utf-8 -*-

from functools import wraps
import warnings


def deprecated(will_be=None, on_version=None, name=None):
    """
    Function decorator that warns about deprecation upon function invocation.
    :param will_be: str representing the target action on the deprecated function
    :param on_version: tuple representing a SW version
    :param name: name of the entity to be deprecated (useful when decorating
    __init__ methods so you can specify the deprecated class name)
    :return: callable
    """
    def outer_function(function):
        """TODO: Implement this function"""
        @wraps(function)
        def inner_function(*args, **kwargs):
            func_name = name if name else function.__name__
            warning_parts = [f"'{func_name}' is deprecated"]
        
            if will_be:
                warning_parts.append(f"will be {will_be}")
            if on_version:
                warning_parts.append(f"on version {on_version}")
        
            warning_message = " and ".join(warning_parts)
            warnings.warn(warning_message, DeprecationWarning, stacklevel=2)
            return function(*args, **kwargs)
        return inner_function

    return outer_function

