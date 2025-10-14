"""
Problem 1: List Operations and Comprehensions
Practice working with Python lists - creating, modifying, filtering, and transforming them.
"""

def create_number_list(start, end):
    """Create a list of numbers from start to end (inclusive)."""
    if start <= end:
        return list(range(start, end + 1))
    # optionnel: supporte la séquence descendante si start > end
    return list(range(start, end - 1, -1))


def filter_even_numbers(numbers):
    """Return a new list containing only the even numbers."""
    return [n for n in numbers if isinstance(n, int) and n % 2 == 0]


def square_numbers(numbers):
    """Return a new list with each number squared."""
    return [n ** 2 for n in numbers]


def find_max_min(numbers):
    """Find the maximum and minimum values in a list."""
    if not numbers:
        return (None, None)
    return (max(numbers), min(numbers))


def remove_duplicates(items):
    """Remove duplicate items from a list while preserving order."""
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def merge_lists(list1, list2):
    """
    Merge two lists, alternating elements from each.
    If one list is longer, append remaining elements.
    """
    result = []
    max_len = max(len(list1), len(list2))
    for i in range(max_len):
        if i < len(list1):
            result.append(list1[i])
        if i < len(list2):
            result.append(list2[i])
    return result


def list_statistics(numbers):
    """
    Calculate statistics for a list of numbers.
    Returns a dict with 'sum', 'average', 'count', 'max', 'min'.
    """
    if not numbers:
        return None
    total = sum(numbers)
    count = len(numbers)
    return {
        "sum": total,
        "average": total / count,
        "count": count,
        "max": max(numbers),
        "min": min(numbers),
    }


def chunk_list(items, chunk_size):
    """Split a list into chunks of specified size."""
    if chunk_size is None or chunk_size <= 0:
        raise ValueError("chunk_size must be a positive integer")
    chunks = []
    for i in range(0, len(items), chunk_size):
        chunks.append(items[i:i + chunk_size])
    return chunks
