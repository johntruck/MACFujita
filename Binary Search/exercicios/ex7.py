# Median of Two Sorted Arrays
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        m,n=len(nums1),len(nums2)
        if len(nums1)>len(nums2):
            m,n=len(nums2),len(nums1)
            temp = nums2
            nums2=nums1
            nums1=temp
            
        l,r,metade=0,m,(m+n+1)//2
        while l<=r:
            i1=(l+r)//2
            i2=metade-i1

            maxl1= float("-inf") if i1==0 else nums1[i1-1]
            minr1= float("inf") if i1==m else nums1[i1]
            maxl2= float("-inf") if i2==0 else nums2[i2-1]
            minr2= float("inf") if i2==n else nums2[i2]

            if maxl1<=minr2 and maxl2<=minr1:
                if (m+n)%2==0:
                    return (max(maxl1,maxl2)+min(minr1,minr2))/2
                else:
                    return max(maxl1,maxl2)
            elif maxl1 > minr2:
                r=i1-1
            else:
                l=i1+1