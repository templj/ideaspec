"""General-purpose data processing utilities."""


def flatten_list[T](items: list[list[T]]) -> list[T]:
    """Flatten a list of lists by one level.

    Args:
        items: A list containing lists of values.

    Returns:
        A new list containing the values in their original order.
    """
    return [item for sublist in items for item in sublist]
