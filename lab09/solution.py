import numpy as np


def make_hours() -> list[int]:
    return np.arange(0, 22, 3).tolist()

def vector_report(values: list[float]) -> dict:
    result = {}
    values = np.array(values)

    result['third'] = float(values[2])
    result['last'] = float(values[-1])
    result['middle'] = values[2:6].tolist()
    result['every_second'] = values[::2].tolist()
    result['reversed'] = values[::-1].tolist()

    return result

def change_vector(values: list[float]) -> list[float]:
    values = np.array(values)
    changed_values = values.copy()

    changed_values[2:5] = 99
    changed_values[::2] = -1

    return changed_values.tolist()

def cap_above(values: list[float], limit: float) -> list[float]:
    values = np.array(values)
    changed_values = values.copy()

    mask = changed_values > limit
    changed_values[mask] = limit

    return changed_values.tolist()

def celsius_to_fahrenheit(values: list[float]) -> list[float]:
    values = np.array(values)

    return (values * 9 / 5 + 32).tolist()


print(vector_report([0, 3, 6, 9, 12, 15, 18, 2]))

