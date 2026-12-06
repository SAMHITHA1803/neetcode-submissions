class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        res=[]
        for num in nums:
            count[num]=count.get(num,0)+1
        countlist=[[] for i in range(len(nums)+1)]
        for x,freq in count.items():
            countlist[freq].append(x)
        for i in range(len(countlist)-1,0,-1):
            for num in countlist[i]:
                res.append(num)
                if len(res)==k:
                    return res
        

        