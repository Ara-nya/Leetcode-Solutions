class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        for i in range(len(arr)):
            if ((i == 0 or arr[i] > arr[i-1]) and (i == len(arr) - 1 or arr[i] > arr[i+1])):
                return i