"""
Count the maximum number of consecutive zeros in the decimal representation of a positive integer.
各十百千...逐一去除
逐一累計

|方法	|時間複雜度	|可讀性|	備註|
|---------|------|---------|------|
|原本的 while 迴圈|	O(L)|	中	不需要轉字串；n=0 會回傳 0|
|regex 0+|	O(L)|	高|	最簡潔，我最推薦|
|groupby|	O(L)|	高|	可以套用到其他「連續相同元素」的問題|
|split / translate|	O(L)|	高|	想法是「用非 0 的數字切開」|
|"0"*k in s|	O(L²)	高|	直覺，但效率較差|
|遞迴|	O(L)	中|	有遞迴深度上限|
"""
def	countZero(n):
  count, max_count = 0, 0		# 初設為0
  while n > 0:
    d = n % 10				# 取得個位數字
    if d == 0:					# 個位數字為0
      count += 1				# 計數器加1
      max_count = max(max_count, count)	# max_count紀錄目前最大
    else:
      count = 0				# 個位數字不為0則計數器歸零
    n = n // 10				# 去除1位數字
  return max_count			#max_count是答案
n = int(input())
print(countZero(n))	

import re

def count_zero_regex(n: int) -> int:
    """正規表示式抓出所有連續 0"""
    runs = re.findall(r"0+", str(abs(n)))
    return max(map(len, runs), default=0)

from itertools import groupby

def count_zero_groupby(n: int) -> int:
    """使用 groupby 抓出所有連續 0"""
    return max(
        (len(list(g)) for digit, g in groupby(str(abs(n))) if digit == "0"),
        default=0,
    )

def count_zero_split(n: int) -> int:
    """使用 split 抓出所有連續 0"""
    return max(len(part) for part in re.split(r"[1-9]", str(abs(n))))

def count_zero_translate(n: int) -> int:
    """使用 translate 抓出所有連續 0"""
    table = str.maketrans("123456789", " " * 9)
    return max(map(len, str(abs(n)).translate(table).split()), default=0)

def count_zero_probe(n: int) -> int:
    """使用 probe 抓出所有連續 0"""
    s = str(abs(n))
    k = 0
    while "0" * (k + 1) in s:
        k += 1
    return k

def count_zero_recursive(n: int, cur: int = 0, best: int = 0) -> int:
    """使用遞迴抓出所有連續 0"""
    if n == 0:
        return best
    d = n % 10
    cur = cur + 1 if d == 0 else 0
    return count_zero_recursive(n // 10, cur, max(best, cur))

if __name__ == "__main__":
    print(f"請輸入數字 n，程式會計算 n 的十進位表示中，連續 0 的最大數量")
    n= int(input())
    print(f"n={n}, max consecutive zeros={countZero(n)}")
    print(count_zero_regex(n))
    print(count_zero_groupby(n))
    print(count_zero_split(n)) 
    print(count_zero_translate(n))
    print(count_zero_probe(n))
    print(count_zero_recursive(n))