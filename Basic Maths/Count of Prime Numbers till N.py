class Solution:
    def countPrimes(self, n):
        if n < 3:
            return 0

        # is_prime[i] stays True if i has no smaller divisor
        is_prime = [True] * n
        is_prime[0] = is_prime[1] = False

        i = 2
        while i * i < n:
            if is_prime[i]:
                # Start at i*i, since smaller multiples were already marked
                for j in range(i * i, n, i):
                    is_prime[j] = False
            i += 1

        return sum(is_prime)