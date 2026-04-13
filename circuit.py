from typing import Dict, List, Any
from element import CircuitElement
from fabric import ElementFabric


class Circuit:
    # Класс для представления электрической схемы
    def __init__(self, config: Dict[str, Any]):
       # Конфигурация схемы из JSON.
        self.name = config['scheme_parameters']['name']
        self.nodes = config['scheme_parameters']['count_nodes']
        self.branches = config['scheme_parameters']['count_branches']
        self.h = config['scheme_parameters']['step']
        self.simulation_time = config['scheme_parameters']['simulation_time']
        self.elements: List[CircuitElement] = []

        # Создание элементов через фабрику
        for element_config in config['scheme_elements']:
            self.elements.append(ElementFabric.create_element(element_config))

    def get_element_by_name(self, name: str) -> CircuitElement:
        # Поиск элемента по имени
        for elem in self.elements:
            if elem.name == name:
                return elem
        raise ValueError(f"Элемент {name} не найден")

    def get_potential(self, node: int) -> float:
        return 0.0