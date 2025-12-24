import random

import numpy as np
import matplotlib.pyplot as plt


class Plotter:

    def __init__(self, xlabel: str = "", ylabel: str = "", title: str = ""):
        self.plt = plt
        self.plt.xlabel(xlabel)
        self.plt.ylabel(ylabel)
        self.plt.title(title)
        self.colors = ['b', 'g' ,'r', 'c', 'm', 'y', 'k', 'w']

    def add_plot(self, x_points: np.ndarray, y_points: np.ndarray, color: str = 'b', label: str = ""):
        self.plt.plot(x_points, y_points, c=color, label=label)

    def set_title(self, title: str):
        self.plt.title(title)

    def get_colors_for(self, plots_amount: int):
        result_colors = []
        for _ in range(plots_amount // len(self.colors)):
            result_colors.extend(self.colors)
        result_colors.extend(self.colors[:(plots_amount % len(self.colors))])
        return result_colors



    def show(self):
        self.plt.show()



if __name__ == "__main__":
    x_points = np.arange(1, 10, 1)
    colors = ["r", "g", "b", "m"]
    plotter = Plotter(title="test")
    print(plotter.get_colors_for(20))
    # for x, c in zip(x_points, colors):
    #     plotter.add_plot(x_points, np.array([random.randrange(1, 10) for _ in range(10)]), color=c)

    # plotter.show()
    
