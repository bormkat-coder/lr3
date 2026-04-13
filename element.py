from abc import ABC, abstractmethod

class CircuitElement(ABC):
    def __init__(self, config):
        self.start_node = config['start_node']
        self.end_node = config['end_node']
        self.branch = config['branch']
        self.name = config['name']
        self.h = config.get('step', 0.00005)

        self.current = 0.0
        self.fi_begin = 0.0 #потенциал начала
        self.fi_end = 0.0 #потенциал конца


    @abstractmethod
    def get_E(self, time):
        pass

    @abstractmethod
    def get_R(self):
        pass


    def set_fi_begin(self, value): #задаем потенциал узла
        self.fi_begin = value

    def set_fi_end(self, value):
        self.fi_end = value

    def set_current(self, value):
        self.current = value

    def get_node_begin(self): #возвращаем узел
        return self.start_node

    def get_node_end(self):
        return self.end_node

    def calculate_current_source(self, time):
        return 0.0