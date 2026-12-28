class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        vocab = set()
        for n in nums:
            if n not in vocab:
                vocab.add(n)
            else:
                return True
                break
        return False
                