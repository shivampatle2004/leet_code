class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k=[]
        c=0
        for i in nums:
            if i not in k :
                k.append(i)
            else:
                c=c+1
        nums[:]=k        
        for i in range(0,c):
            nums.append(0)
        return len(k)    




              
        