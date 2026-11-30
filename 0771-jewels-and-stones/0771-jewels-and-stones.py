class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        cou=0
        for i in stones:
            if i in jewels:
                cou+=1
        return cou
