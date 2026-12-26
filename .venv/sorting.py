from collections.abc import Generator


def bubble_sort_steps(
    values: list[int],
) -> Generator[tuple[list[int], tuple[int, int] | None, int], None, None]:
    """Генерирует шаги сортировки: (текущий_массив, сравниваемые_индексы, граница_отсортированных)."""
    arr = list(values)
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - i - 1):
            yield list(arr), (j, j + 1), n - i
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    yield list(arr), None, 0