class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        freqs = {}
        for c in s:
            freqs[c] = freqs.get(c, 0) + 1

        res = []
        cur_len = 0
        cur = {}
        for c in s:            
            if c not in cur:
                cur_len += freqs[c]
                cur[c] = freqs[c] - 1
            else:
                cur[c] -= 1
            
            if cur[c] == 0:
                cur.pop(c)
            
            if len(cur) == 0:
                res.append(cur_len)
                cur_len = 0

        return res


