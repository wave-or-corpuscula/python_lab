import time
from typing import Tuple, Any, Callable

from pympler import asizeof


class MeasureTime:

    def __init__(self, func: Callable):
        self.func = func

    def __call__(self, *args, **kwargs) -> Tuple[float, Any]:
        start = time.perf_counter()
        result = self.func(*args, **kwargs)
        duration = time.perf_counter() - start
        return (duration, result)
    
class MeasureMemory:

    def __init__(self, func: Callable):
        self.func = func

    def __call__(self, *args, **kwargs) -> Tuple[int, Any]:
        result = self.func(*args, **kwargs)
        return (asizeof.asizeof(result), result)


class MeasurementResult:
    value: Any
    time: float
    memory: int

    def __init__(self, value: Any, time: float, memory: int):
        self.value = value
        self.time = time
        self.memory = memory


class Measure:

    def __init__(self, func: Callable):
        self.func = func

    def __call__(self, *args, **kwargs) -> MeasurementResult:
        start = time.perf_counter()
        value = self.func(*args, **kwargs)
        duration = time.perf_counter() - start

        return  MeasurementResult(value, duration, asizeof.asizeof(value))
        
def test() -> int:
    time.sleep(2)
    return 0


if __name__ == "__main__":
    qtest = MeasureTime(test)
    dur, res = qtest()
    print(dur, res)