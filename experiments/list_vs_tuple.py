import gc
from typing import Callable

import numpy as np

from utils import MeasureTime, MeasureMemory, AbstractExperiment


def create_list_n(n: int):
        return [i for i in range(n)]

def create_tuple_n(n: int):
    return tuple(range(n))


class CreateTimeTest(AbstractExperiment):

    def __init__(self, round: int = 6, xlb: str = "", ylb: str = "", title: str = ""):
        super().__init__(round, xlb, ylb, title)

    def get_value(self, result):
        return result[0]


class MemoryUsageTest(AbstractExperiment):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def get_value(self, value):
        return value[0]


def feed_list(func: Callable):
    def wrapper(n: int):
        return func([i for i in range(n)])
    return wrapper

def feed_tuple(func: Callable):
    def wrapper(n: int):
        return func(tuple(range(n)))
    return wrapper

@feed_list
@MeasureTime
def iterate_list(l: list):
    return sum(l)

@feed_tuple
@MeasureTime
def iterate_tuple(t: tuple):
    return sum(t)

class IterationTimeTest(AbstractExperiment):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def get_value(self, value):
        return value[0]

@MeasureTime
def modify_list_n(n: int):
    l = []
    for i in range(n):
        l += [i]
    return l

@MeasureTime
def modify_tuple_n(n: int):
    t = ()
    for i in range(n):
        t += (i,)
    return t


class ModifyTimeTest(AbstractExperiment):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def get_value(self, value):
        return value[0]


if __name__ == "__main__":

    print(f"tuple[]:     {gc.is_tracked(tuple())}")
    print(f"tuple[int]:  {gc.is_tracked(tuple((1, 2, 3)))}")
    print(f"tuple[list]: {gc.is_tracked(tuple(([1, 2, 3], ["a"])))}")
    print(f"list[int]:   {gc.is_tracked([1, 2, 3])}")

    x_points = np.arange(100, 100000, 100)

    exp_create = CreateTimeTest(title="Time creation test")
    exp_create.add_case(MeasureTime(create_list_n), "list")
    exp_create.add_case(MeasureTime(create_tuple_n), "tuple")
    exp_create.experiment(x_points)
    exp_create.show_results()

    exp_memory = MemoryUsageTest(title="Memory usage test")
    exp_memory.add_case(MeasureMemory(create_list_n), "list")
    exp_memory.add_case(MeasureMemory(create_tuple_n), "tuple")
    exp_memory.experiment(x_points)
    exp_memory.show_results()

    exp_iteration = IterationTimeTest(title="Iteration test")
    exp_iteration.add_case(iterate_list, "list")
    exp_iteration.add_case(iterate_tuple, "tuple")
    exp_iteration.experiment(x_points)
    exp_iteration.show_results()

    x_points = np.arange(100, 1000, 10)

    exp_modificatoin = ModifyTimeTest(title="Modification test")
    exp_modificatoin.add_case(modify_list_n, "list")
    exp_modificatoin.add_case(modify_tuple_n, "tuple")
    exp_modificatoin.experiment(x_points)
    exp_modificatoin.show_results()


