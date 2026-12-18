class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        rows, cols = len(land), len(land[0])
        ans = []
        for r in range(rows):
            for c in range(cols):
                if land[r][c]:  # the top left corner of a new field
                    r2 = r
                    while r2 < rows and land[r2][c]:
                        c2 = c
                        while c2 < cols and land[r2][c2]:
                            land[r2][c2] = 0
                            c2 += 1
                        r2 += 1
                    ans.append([r, c, r2 - 1, c2 - 1])
        return ans