class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        lista = set()
        for num in nums:
            if num in lista:
                return True
            lista.add(num)
        return False