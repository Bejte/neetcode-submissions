class Solution:
    def validWordSquare(self, words: List[str]) -> bool:
        for y in range(len(words)):
            for x in range(len(words[y])):
                print("y ",y)
                print("x ",x)
                if x >= len(words) or y >= len(words[x]) or words[x][y] != words[y][x]:
                    return False
            
        return True