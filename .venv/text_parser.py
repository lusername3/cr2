import re

_ARRAY_PATTERN = re.compile(r"^\s*-?\d+(?:\s*[,;\s]\s*-?\d+)*\s*$")


def parse_int_array(
    raw_text: str,
    min_len: int = 2,
    max_len: int = 14,
    min_val: int = 1,
    max_val: int = 100,
) -> list[int]:
    """Проверяет строку регулярным выражением и возвращает список целых чисел."""
    if not raw_text or not _ARRAY_PATTERN.match(raw_text):
        raise ValueError("INVALID_FORMAT")

    numbers = [int(token) for token in re.findall(r"-?\d+", raw_text)]
    if not (min_len <= len(numbers) <= max_len):
        raise ValueError("INVALID_LENGTH")
    if any(n < min_val or n > max_val for n in numbers):
        raise ValueError("OUT_OF_RANGE")
    return numbers