class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        from functools import lru_cache
        
        @lru_cache(maxsize=None)
        def dfs(i, j, diff):
            # Both strings fully consumed
            if i == len(s1) and j == len(s2):
                return diff == 0
            
            # s1 has a digit run — try all valid splits (1, 2, or 3 digits)
            if i < len(s1) and s1[i].isdigit():
                for k in range(i, min(i + 3, len(s1))):
                    if not s1[k].isdigit():
                        break
                    val = int(s1[i:k+1])
                    if dfs(k + 1, j, diff + val):
                        return True
                return False
            
            # s2 has a digit run
            if j < len(s2) and s2[j].isdigit():
                for k in range(j, min(j + 3, len(s2))):
                    if not s2[k].isdigit():
                        break
                    val = int(s2[j:k+1])
                    if dfs(i, k + 1, diff - val):
                        return True
                return False
            
            # Both are letters (or one is at end)
            if diff == 0:
                # Must match character by character
                return (i < len(s1) and j < len(s2) and s1[i] == s2[j]
                        and dfs(i + 1, j + 1, 0))
            elif diff > 0:
                # s1 is ahead by `diff` chars; s2's letter fills the gap
                return (j < len(s2) and s2[j].isalpha()
                        and dfs(i, j + 1, diff - 1))
            else:
                # s2 is ahead; s1's letter fills the gap
                return (i < len(s1) and s1[i].isalpha()
                        and dfs(i + 1, j, diff + 1))
        
        return dfs(0, 0, 0)   