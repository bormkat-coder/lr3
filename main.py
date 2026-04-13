import json
from circuit import Circuit
from calculation import CircuitSolver
from charts import CircuitPlotter


def load_config(file_path: str) -> dict:
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def main():
    # 1. Загрузка конфигурации
    config = load_config('scheme4.json')

    # 2. Создание схемы
    circuit = Circuit(config)

    # 3. Моделирование
    solver = CircuitSolver(circuit)
    solver.simulate()

    # 4. Визуализация
    plotter = CircuitPlotter(solver)
    plotter.plot_all(config['scheme_parameters']['list_measurements_objects'])


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        import traceback
        print(f"Ошибка: {e}")
        traceback.print_exc()


