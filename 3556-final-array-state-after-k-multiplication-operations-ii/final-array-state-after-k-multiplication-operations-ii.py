from heapq import heapify, heappop, heappush
class Solution(object):
    # Use a min-heap of (value, index) to break ties.
    # Simulate until the heap's minimum reaches the initial maximum M.
    # Then values lie in [M, M * multiplier), so selections cycle in heap order.
    # Apply full cycles and the remaining prefix using modular exponentiation.
    def getFinalState(self, nums, k, multiplier):
        MOD = 10 ** 9 + 7
        if multiplier == 1:
            return nums
        n = len(nums)
        maximum = max(nums)
        heap = [(x, i) for i, x in enumerate(nums)]
        heapify(heap)
        while k > 0 and heap[0][0] < maximum:
            value, i = heappop(heap)
            heappush(heap, (value * multiplier, i))
            k -= 1
        heap.sort()
        cycles, extra = divmod(k, n)
        factor = pow(multiplier, cycles, MOD)
        result = [0] * n
        for rank, (value, i) in enumerate(heap):
            result[i] = value * factor * (multiplier if rank < extra else 1) % MOD
        return result
