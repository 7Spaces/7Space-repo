def longest_palindrome(s: str) -> str:
    if len(s) < 2:
        return s
    best_l, best_r = 0, 0
    for i in range(len(s)):
        for l, r in ((i, i), (i, i + 1)):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l > best_r - best_l:
                    best_l, best_r = l, r
                l -= 1
                r += 1
    return s[best_l : best_r + 1]
