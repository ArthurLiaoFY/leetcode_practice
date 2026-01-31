import time
from functools import partial


class Timer:
    def __init__(self, func):
        self.func = func

    def __call__(self, *args, **kwargs):
        start_time = time.time()
        result = self.func(*args, **kwargs)
        end_time = time.time()
        print(f"Execution time: {end_time - start_time:.6f} seconds")
        return result

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return partial(self.__call__, instance)
