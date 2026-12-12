class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        M = len(wordList[0])
        hmap = {} # map string with * to words

        for word in wordList:
            for i in range(M):
                temp = list(word)
                temp[i] = '*'
                temp = ''.join(temp)
                if not hmap.get(temp):
                    hmap[temp] = [word]
                else:
                    hmap[temp].append(word)

        
        # traversal - bfs to gaurantee the shortest path
        q = collections.deque()
        q.append((beginWord, 0))
        seen = {beginWord}


        while q:
            cur, steps = q.popleft()
            if cur == endWord:
                return steps + 1

            for i in range(M):
                temp = list(cur)
                temp[i] = '*'
                temp = ''.join(temp)
                words = hmap.get(temp)
                if words is None:
                    continue
                
                for word in words:
                    if word in seen:
                        continue

                    seen.add(word)
                    q.append((word, steps + 1))
        
        return 0        


                
