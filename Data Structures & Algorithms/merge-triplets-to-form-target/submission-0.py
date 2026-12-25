class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        a, b, c = target[0], target[1], target[2]
        res = [0] * len(target)

        for triplet in triplets:
            x, y, z = triplet[0], triplet[1], triplet[2]

            flag = False
            if a == x and y <= b and z <= c:
                flag = True
            elif b == y and x <= a and z <= c:
                flag = True
            elif c == z and x <= a and y <= b:
                flag = True
            
            if flag:
                res[0] = max(res[0], x)
                res[1] = max(res[1], y)
                res[2] = max(res[2], z)

        return res == target