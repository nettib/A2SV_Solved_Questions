class Solution:
    def myPow(self, x: float, n: int) -> float:
        
        def pw(x, n):
            if n == 0: return 1

            res = pw(x, n // 2)
            if n % 2 == 0:
                return res * res
            if n % 2 != 0:
                return x * (res * res)
        
        if n < 0:
            return 1 / pw(x, abs(n))
        return pw(x, n)
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna