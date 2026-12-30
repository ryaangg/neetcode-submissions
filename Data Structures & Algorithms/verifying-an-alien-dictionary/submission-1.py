class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        l,r = 0,0
        while r+1 < len(words):
            if len(words[l]) <= len(words[r+1]):
                for j in range(len(words[l])):
                    if (order.index(words[l][j]) == order.index(words[r+1][j])):
                        continue
                    elif (order.index(words[l][j]) < order.index(words[r+1][j])):
                        break
                    elif (order.index(words[l][j]) > order.index(words[r+1][j])):
                        return False
            else:
                for j in range(len(words[r+1])):
                    if (order.index(words[l][j]) == order.index(words[r+1][j])):
                        continue
                    elif (order.index(words[l][j]) < order.index(words[r+1][j])):
                        break
                    elif (order.index(words[l][j]) > order.index(words[r+1][j])):
                        return False
                else:
                    return False
            l +=1
            r +=1
        return True



        