# Sum the squares of the even integers on stdin; odds are ignored.
# Negative evens count too: squaring removes the sign either way.
import sys
print(sum(x*x for x in map(int, sys.stdin.buffer.read().split()) if not x & 1))
