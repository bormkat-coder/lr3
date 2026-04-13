
from element import CircuitElement
import math



class Resistor(CircuitElement):
    def __init__(self, config):
        super().__init__(config)
        self.resistance = config['resistance']

    def get_R(self):
        return self.resistance

    def get_E(self, time):
        return 0.0



class Inductor(CircuitElement):
    def __init__(self, config):
        super().__init__(config)
        self.L = config.get('inductance', 1.0)
        self.I_prev = config.get('initial_current', 0.0)
        self.V_prev = 0.0

    def get_R(self):
        return 2 * self.L / self.h

    def get_E(self, time):
        return self.I_prev * self.get_R() + self.V_prev

    def set_current(self, value):
        self.V_prev = (value - self.I_prev) * self.get_R() - self.V_prev
        self.I_prev = value
        self.current = value



class Capacitor(CircuitElement):
    def __init__(self, config):
        super().__init__(config)
        self.C = config.get('capacitance', 1.0)
        self.U_prev = config.get('initial_voltage', 0.0)
        self.I_prev = 0.0

    def get_R(self):
        return self.h / (2 * self.C)

    def get_E(self, time):
        return -self.U_prev

    def calculate_current_source(self, time):
        return -self.I_prev

    def set_fi_begin(self, value):
        self.U_prev = value
        self.fi_begin = value

    def set_current(self, value):
        self.I_prev = value
        self.current = value


class VoltageSource(CircuitElement):
    def __init__(self, config):
        super().__init__(config)
        self.amplitude = config['amplitude']
        self.frequency = config.get('frequency', 0.0)
        self.phase = math.radians(config.get('initial_phase', 0.0))
        self.type = config['type_element']

    def get_R(self):
        return 0.0

    def get_E(self, time):
        if self.type == "E_DC":
            return self.amplitude
        return self.amplitude * math.sin(2 * math.pi * self.frequency * time + self.phase)


class CurrentSource(CircuitElement):
    def __init__(self, config):
        super().__init__(config)
        self.amplitude = config['amplitude']
        self.type = config['type_element']
        self.frequency = config.get('frequency', 0.0)
        self.phase = math.radians(config.get('initial_phase', 0.0))

    def get_R(self):
        return 0.0

    def get_E(self, time):
        return 0.0

    def calculate_current_source(self, time):
        if self.type == "J_DC":
            return self.amplitude
        return self.amplitude * math.sin(2 * math.pi * self.frequency * time + self.phase)