import random
from typing import List


def sub_partition(array: List[int], start: int, end: int, idx_pivot: int) -> int:
    if not (start <= idx_pivot <= end):
        raise ValueError("idx_pivot must be between start and end")

    array[start], array[idx_pivot] = array[idx_pivot], array[start]
    pivot = array[start]
    i = start + 1
    j = start + 1

    while j <= end:
        if array[j] <= pivot:
            array[j], array[i] = array[i], array[j]
            i += 1
        j += 1

    array[start], array[i - 1] = array[i - 1], array[start]
    return i - 1


def quicksort(array: List[int], start: int = 0, end: int | None = None) -> None:
    if end is None:
        end = len(array) - 1

    if end - start < 1:
        return

    idx_pivot = random.randint(start, end)
    pivot_idx = sub_partition(array, start, end, idx_pivot)
    quicksort(array, start, pivot_idx - 1)
    quicksort(array, pivot_idx + 1, end)


class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        quicksort(nums)
        return nums