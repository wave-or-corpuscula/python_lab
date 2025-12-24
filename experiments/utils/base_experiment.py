from abc import ABC, abstractmethod
from typing import Callable

import numpy as np

from . import Plotter
from . import MeasureTime


class AbstractExperiment(ABC):

    def __init__(self, round: int = 6,  xlabel: str = "", ylabel: str = "", title: str = ""):
        self.title = title
        self.plotter = Plotter(xlabel, ylabel, title)
        self.cases = {}
        self.results = []
        self.args = np.ndarray(1)
        self.round = round

    def add_case(self, case: Callable, label: str = ""):
        self.cases[case] = label

    @abstractmethod
    def get_value(self, value):
        return value

    def experiment(self, args: np.ndarray):
        self.args = args
        for case in self.cases:
            self.results.append([self.get_value(case(arg)) for arg in args])

    def show_results(self):
        if self.results is None:
            return
        print(self.title)
        colors = self.plotter.get_colors_for(len(self.cases))
        for case_lb, result, color in zip(self.cases.values(), np.array(self.results), colors):
            self.plotter.add_plot(self.args, result, color, case_lb)
            print(f"{case_lb}: min = {result.min():.{self.round}f}, max = {result.max():.{self.round}f}, avg = {np.average(result):.{self.round}f}")
        self.plotter.show()


def create_list_n(n: int):
    return [i for i in range(n)]


def create_tuple_n(n: int):
    return tuple(range(n))


class CreateTimeTest(AbstractExperiment):

    def __init__(self, round: int = 6, xlb: str = "", ylb: str = "", title: str = ""):
        super().__init__(round, xlb, ylb, title)

    def get_value(self, result):
        return result[0]



if __name__ == "__main__":
    x_points = np.arange(100, 100000, 100)

    exp_create = CreateTimeTest(title="Time creation test")
    exp_create.add_case(MeasureTime(create_list_n), "list")
    exp_create.add_case(MeasureTime(create_tuple_n), "tuple")
    exp_create.experiment(x_points)
    exp_create.show_results()

