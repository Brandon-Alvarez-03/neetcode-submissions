import heapq
from typing import List


def heap_pop(heap: List[int]) -> List[int]:
    # return [heapq.heappop(heap) for _ in range(len(heap))]
    heap_decon = []
    for _ in range(len(heap)):
        try:
            heap_decon.append(heapq.heappop(heap))
        except IndexError:
            return "your range is too high big fella"
    return heap_decon

# do not modify below this line
print(heap_pop([1, 2, 3]))
print(heap_pop([1, 3, 2]))
print(heap_pop([6, 7, 8, 12, 9, 10]))
