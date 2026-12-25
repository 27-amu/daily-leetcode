"""LeetCode 1108: Defanging an IP Address (Easy)
https://leetcode.com/problems/defanging-an-ip-address
"""


# Copy this class to LeetCode.
class Solution:
    def defangIPaddr(self, address):
        answer = ""
        for ch in address:
            if ch == ".":
                answer += "[.]"
            else:
                answer += ch
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.defangIPaddr("1.1.1.1") == "1[.]1[.]1[.]1"
    assert s.defangIPaddr("255.100.50.0") == "255[.]100[.]50[.]0"
    print("All tests passed")
