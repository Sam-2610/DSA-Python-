"""Returns true if n is a Perfect Numberby using divisor pairs up to sqrt(n)."""
def is_perfect_number(self, n):
        # Numbers less than or equal to 1 cannot be perfect.
        if n <= 1:
            return False

        # Starts with 1 because it is always a proper divisor for n > 1.
        sum_of_divisors: int = 1
        i: int = 2

        while i * i <= n:
            # Only exact divisors can contribute to the divisor sum.
            if n % i == 0:
                # Add the divisor only once when i is the square root of n.
                if i * i == n:
                    sum_of_divisors += i
                else:
                    # Add both paired divisors because both are proper divisors.
                    sum_of_divisors += i + (n // i)
            i += 1

        return sum_of_divisors == n


