class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s) or t == "" :
            return ""
        #use two hashmap, one for freq of char in t, one for window
        window, countT = {}, {}
        #count freq of char in t
        for char in t:
            countT[char] = countT.get(char,0) + 1
#variable have record how much char we had satisfy in window
#variable need record how much char we need to satisfy in window -> distince char in hashmap: countT
        have, need = 0, len(countT)
        result, resLen = [-1,-1], float("infinity")
        left = 0
        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(char,0) + 1
        #if char.count in window satisfy the char count in countT, add have by 1
            if char in countT and window[char] == countT[char]:
                have = have + 1
            #shrink window until no longer satisfy the char need
            while have == need:
            #update our result while it still satisfy and shorter than result we had
                if (right - left + 1) < resLen:
                    resLen = right - left + 1
                    result = [left, right]
                #pop the char we have in left pointer from window
                window[s[left]] = window[s[left]] - 1
                #check if it still satisfy the condition of have and need
                if s[left] in countT and window[s[left]] < countT[s[left]]:
                    have = have - 1
                left = left + 1
        left, right = result
        if resLen != float("infinity"): return s[left:right + 1]
        else: return ""

        