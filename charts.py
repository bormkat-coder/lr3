import matplotlib.pyplot as plt
import numpy as np
from typing import List

class CircuitPlotter:
    def __init__(self, solver):
        self.solver = solver

    def _time_ms(self):
        return np.asarray(self.solver.history['time']) * 1000

    def _create_plot(self, x, y, title, xlabel, ylabel, color='b'):
        plt.figure(figsize=(10, 6))
        plt.plot(x, y, color, linewidth=2)
        plt.title(title, fontsize=14)
        plt.xlabel(xlabel, fontsize=12)
        plt.ylabel(ylabel, fontsize=12)
        plt.grid(True)
        plt.show()

    def plot_element(self, element_name: str):
        element = self.solver.circuit.get_element_by_name(element_name)
        branch = element.branch

        time_ms = self._time_ms()

        currents = [I[branch, 0] for I in self.solver.history['I']]
        voltages = [U[branch, 0] for U in self.solver.history['U']]

        self._create_plot(time_ms, currents,
                          f"Ток через {element_name}",
                          "Время, мс", "Ток, А", 'r')

        self._create_plot(time_ms, voltages,
                          f"Напряжение на {element_name}",
                          "Время, мс", "Напряжение, В", 'g')

    def plot_node(self, node: int):
        time_ms = self._time_ms()
        potentials = [f[node - 1, 0] for f in self.solver.history['F']]

        self._create_plot(time_ms, potentials,
                          f"Потенциал узла {node}",
                          "Время, мс", "Потенциал, В", 'b')

    def plot_all(self, objects: List[str]):
        for obj in objects:
            if obj.lower().startswith('node'):
                self.plot_node(int(obj.split()[1]))
            else:
                self.plot_element(obj)