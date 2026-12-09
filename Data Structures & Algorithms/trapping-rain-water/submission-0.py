class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, 0
        lr, rl = [], []
        ans = 0
        lent = len(height)
        for i in range(lent):
            if height[i] > l:
                l = height[i]
            lr.append(l)
        for j in range(lent -1, -1, -1):
            if height[j] > r:
                r = height[j]
            rl.append(r)
        rl.reverse()
        for k in range(lent):
            if lr[k] > rl[k]:
                an = rl[k] - height[k]
                if an > 0:
                    ans += an
            elif rl[k] > lr[k]:
                an = lr[k] - height[k]
                if an > 0:
                    ans += an
            else:
                an = lr[k] - height[k]
                if an > 0:
                    ans += an
        return ans

