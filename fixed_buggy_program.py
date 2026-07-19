
from typing import Sequence


def calculate_stats(numbers: Sequence[float | int]) -> dict[str, object]:
    total = sum(numbers)
    count = len(numbers)
    average = total / count

    above_average: list[float | int] = []
    for num in numbers:
        if num > average:
            above_average.append(num)

    return {
        "total": total,
        "average": average,
        "above_average": above_average,
        "above_count": len(above_average)
    }

scores = [85, 92, 78, 95, 88, 70, 93]
result = calculate_stats(scores)

print(f"Total: {result['total']}")
print(f"Average: {result['average']}")
print(f"Above average: {result['above_count']}")
