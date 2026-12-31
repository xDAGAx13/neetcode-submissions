class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        
        freq = [0] * 128
        for char in t:
            freq[ord(char)] += 1
            
        left = 0
        required = len(t)
        minLength = float('inf') # Cleaner than 2**31 in Python
        start = 0
        
        for i in range(len(s)):
            if freq[ord(s[i])] > 0:  # Fixed: > 0 instead of > 1
                required -= 1
            freq[ord(s[i])] -= 1
            
            while required == 0:
                if i - left + 1 < minLength:
                    minLength = i - left + 1
                    start = left
                
                freq[ord(s[left])] += 1  # Fixed: added ord()
                if freq[ord(s[left])] > 0:  # Fixed: added ord()
                    required += 1
                left += 1
                
        if minLength == float('inf'):
            return ""
        else:  # Fixed: added colon and slice
            return s[start : start + minLength]