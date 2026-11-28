# 4065. Rearrange Array by Removing Distinct Values
class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        s = set()
        nums.sort()
        ans = []
        # [5,10,16]
        while (len(nums)>0):
            novo_nums = []
            s.update(nums)
            for i,n in enumerate(nums):
                # print(nums, s, ans)
                if n in s:
                    s.remove(n)
                    ans.append(n)
                else:
                    novo_nums.append(n)
            nums = novo_nums
            # print(nums, s, ans)
        return ans