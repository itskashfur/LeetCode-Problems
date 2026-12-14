from typing import List
import numpy as np

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        arr = np.asarray(grid, dtype=np.int32)
        if arr.shape[0] < 2 or arr.shape[1] < 3:
            return 0

        def count_cones(mask: np.ndarray) -> int:
            rows, cols = mask.shape
            # dp[c] tracks the max height of a valid causal cone ending at column c
            dp = mask[0].copy()
            total = 0

            for r in range(1, rows):
                # 3-point spatial stencil: {c-1, c, c+1} from previous row
                left = dp[:-2]
                center = dp[1:-1]
                right = dp[2:]

                interior_min = np.minimum(np.minimum(left, center), right)

                next_dp = np.zeros(cols, dtype=np.int32)
                # Boundary columns (c=0 and c=cols-1) cannot expand symmetrically
                next_dp[0] = mask[r, 0]
                next_dp[-1] = mask[r, -1]
                # Interior columns advance the stencil horizon where mask[r, 1:-1] == 1
                next_dp[1:-1] = mask[r, 1:-1] * (1 + interior_min)

                dp = next_dp
                # A cone of height h >= 2 yields (h - 1) nested pyramids
                total += int(np.sum(np.maximum(dp - 1, 0)))

            return total

        forward_cones = count_cones(arr)
        inverse_cones = count_cones(arr[::-1])
        return forward_cones + inverse_cones        