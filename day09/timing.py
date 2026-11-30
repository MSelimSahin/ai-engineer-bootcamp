import time
import functools

def timer(func):
    """Print the runtime of the function"""
    @functools.wraps(func)
    def wrapper_timer(*args, **kwargs):
        start_time = time.perf_counter()
        value = func(*args, **kwargs)
        end_time = time.perf_counter()
        run_time = end_time - start_time
        print(f"{func.__name__} took {run_time:.4f}s")
        return value
    return wrapper_timer

def measure(func, *args):
    start_time = time.perf_counter()
    value = func(*args)
    end_time = time.perf_counter()
    run_time = end_time - start_time
    return (value, run_time)
