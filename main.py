#!/usr/bin/env python3

import math


def is_prime(n: int) -> bool:
	if n < 2:
		return False
	if n % 2 == 0:
		return n == 2
	r = math.isqrt(n)
	for i in range(3, r + 1, 2):
		if n % i == 0:
			return False
	return True


def two_digit_primes() -> list:
	return [n for n in range(10, 100) if is_prime(n)]


def main() -> None:
	primes = two_digit_primes()
	print("Two-digit primes:")
	print(", ".join(map(str, primes)))


if __name__ == "__main__":
	main()

