class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        count1={}
        count2={} 
        for i in ransomNote:
            count1[i]=count1.get(i,0)+1
        for i in magazine:
            count2[i]=count2.get(i,0)+1
        for i in count1:
            if count1[i]>count2.get(i,0):
                return False
        return True