class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f = sorted(Counter(s).values())
        remove = max(0, len(f) - k)
        return sum(f[:remove])