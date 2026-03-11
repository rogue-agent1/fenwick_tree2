#!/usr/bin/env python3
"""fenwick_tree2 — Binary Indexed Tree for prefix sums and range queries. Zero deps."""

class FenwickTree:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)

    def update(self, i, delta):
        i += 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & (-i)

    def prefix_sum(self, i):
        s, i = 0, i + 1
        while i > 0:
            s += self.tree[i]
            i -= i & (-i)
        return s

    def range_sum(self, l, r):
        return self.prefix_sum(r) - (self.prefix_sum(l - 1) if l > 0 else 0)

    @classmethod
    def from_array(cls, arr):
        ft = cls(len(arr))
        for i, v in enumerate(arr):
            ft.update(i, v)
        return ft

def main():
    arr = [3, 2, -1, 6, 5, 4, -3, 3, 7, 2]
    ft = FenwickTree.from_array(arr)
    print(f"Array: {arr}")
    print(f"Prefix sums: {[ft.prefix_sum(i) for i in range(len(arr))]}")
    print(f"Range sum [2,5]: {ft.range_sum(2, 5)}")
    print(f"Range sum [0,9]: {ft.range_sum(0, 9)}")
    ft.update(3, 4)  # arr[3] += 4
    print(f"After arr[3] += 4, range [2,5]: {ft.range_sum(2, 5)}")

if __name__ == "__main__":
    main()
