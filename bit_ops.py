# ==========================
# 位运算与 bitset 技巧模板
# ==========================

from typing import List

# --------------------------
# 1. 基础位运算
# --------------------------
def lowbit(x: int) -> int:
    return x & -x

def is_power_of_two(x: int) -> bool:
    return x > 0 and (x & (x - 1)) == 0

def count_bits(x: int) -> int:
    return x.bit_count()

# --------------------------
# 2. 子集枚举（位掩码）
# --------------------------
def iterate_subsets(mask: int) -> List[int]:
    """返回 mask 的所有子集（含 0 和自身）。"""
    res = []
    sub = mask
    while True:
        res.append(sub)
        if sub == 0:
            break
        sub = (sub - 1) & mask
    return res

# --------------------------
# 3. bitset 技巧（使用 Python int 作为位集）
# --------------------------
def set_to_bitset(indices: List[int]) -> int:
    """将下标集合转为位集（0-based）。"""
    b = 0
    for i in indices:
        b |= 1 << i
    return b

def bitset_to_set(b: int) -> List[int]:
    res = []
    i = 0
    while b:
        if b & 1:
            res.append(i)
        b >>= 1
        i += 1
    return res

def bitset_shift_left(b: int, k: int) -> int:
    return b << k

def bitset_shift_right(b: int, k: int) -> int:
    return b >> k

# --------------------------
# 示例
# --------------------------
if __name__ == "__main__":
    x = 40
    print("lowbit:", lowbit(x))
    print("is power of two (32):", is_power_of_two(32))
    print("bit count (0b101101):", count_bits(0b101101))

    mask = 0b10110
    print("subsets of 0b10110:", [bin(s) for s in iterate_subsets(mask)])

    bs = set_to_bitset([0, 2, 5])
    print("bitset:", bin(bs))
    print("indices:", bitset_to_set(bs))
    print("shift left 2:", bin(bitset_shift_left(bs, 2)))


