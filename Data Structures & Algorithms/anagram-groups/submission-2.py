class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mylist = [[]]
        map = {}
        for string in strs:
            need = [0]*26
            for ch in string:
                need[ord(ch)-ord('a')]+=1
            need = tuple(need)
            if need not in map:
                map[need]=[]
            map[need].append(string)
        return list(map.values())




            


        