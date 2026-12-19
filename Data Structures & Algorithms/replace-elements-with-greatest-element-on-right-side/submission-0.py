class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)):
            maxright = 0
            for k in range(i+1, len(arr)):
                maxright = max(maxright, arr[k])
            arr[i] = maxright

        arr[len(arr) - 1] = -1

        return arr
        