class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        freqs = {}
        for card in hand:
            freqs[card] = freqs.get(card, 0) + 1

        hand.sort()

        for card in hand:
            if freqs.get(card) <= 0:
                continue
            for i in range(card, card + groupSize):
                if not freqs.get(i) or freqs.get(i) <= 0:
                    return False
                freqs[i] -= 1
        
        return True


            
            