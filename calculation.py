import numpy as np


class CircuitSolver:
    def __init__(self, circuit):
        self.circuit = circuit

        self.I = np.zeros((circuit.branches, 1))
        self.U = np.zeros((circuit.branches, 1))
        self.F = np.zeros((circuit.nodes - 1, 1))

        self.history = {
            'time': [],
            'I': [],
            'U': [],
            'F': []
        }

    def _build_matrix_A(self):
        A = np.zeros((self.circuit.nodes - 1, self.circuit.branches))
        for elem in self.circuit.elements:
            if elem.start_node > 0:
                A[elem.start_node - 1, elem.branch] = 1
            if elem.end_node > 0:
                A[elem.end_node - 1, elem.branch] = -1
        return A

    def _build_matrix_Y(self):
        Y = np.zeros((self.circuit.branches, self.circuit.branches))
        for i, elem in enumerate(self.circuit.elements):
            R = elem.get_R()
            Y[i, i] = 1 / R if R != 0 else 1e8
        return Y

    def step(self, time):
        A = self._build_matrix_A()
        Y = self._build_matrix_Y()

        E = np.array([[elem.get_E(time)] for elem in self.circuit.elements])
        J = np.array([[elem.calculate_current_source(time)] for elem in self.circuit.elements])

        AY = A @ Y
        self.F = -np.linalg.pinv(AY @ A.T) @ (A @ J + AY @ E)

        self.U = A.T @ self.F
        self.I = Y @ (self.U + E) + J

        for elem in self.circuit.elements:
            elem.set_current(self.I[elem.branch, 0])
            elem.set_fi_begin(self.U[elem.branch, 0])
            elem.set_fi_end(0)

        self.history['time'].append(time)
        self.history['I'].append(self.I.copy())
        self.history['U'].append(self.U.copy())
        self.history['F'].append(self.F.copy())

    def simulate(self):
        steps = int(round(self.circuit.simulation_time / self.circuit.h))

        for step in range(steps + 1):
            time = step * self.circuit.h
            self.step(time)