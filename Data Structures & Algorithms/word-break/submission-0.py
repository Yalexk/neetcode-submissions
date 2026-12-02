class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        seen = set()

        def dp(cur):
            if cur in seen: return False

            for word in wordDict:
                candidate = cur + word
                if candidate == s:
                    return True

                n = len(candidate)
                # print(candidate, s[:n])

                if s[:n] == candidate:
                    if dp(candidate):
                        return True

                seen.add(candidate)
            
            return False
        
        return dp("")
                
