def count_substrings(s: str) -> int:
    total = 0
    for center in range(len(s)):
        for left, right in ((center, center), (center, center + 1)):
            l, r = left, right
            while l >= 0 and r < len(s) and s[l] == s[r]:
                total += 1
                l -= 1
                r += 1
    return total
