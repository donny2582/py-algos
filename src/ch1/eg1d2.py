"""
本檔案整理並實作多種判斷整數是否為回文數的方法，並比較各方法的複雜度。

方法	時間	額外空間	備註
原本的 log 寫法	O(L)	O(1)	有浮點誤差；n=0 和負數會出錯
字串反轉	O(L)	O(L)	最簡潔，實際寫程式首選
字串雙指標	O(L)	O(L)	可以提早結束
數學反轉整數	O(L)	O(1)	不轉字串的標準解
反轉一半	O(L/2)	O(1)	面試常考的最佳解
位數串列	O(L)	O(L)	觀念清楚
遞迴	O(L²)	O(L)	適合練習遞迴
"""

from math import floor, log					#要使用數學函式floor, log
def	palindrome(n):
  """以數字運算逐對比較首尾位數，判斷 n 是否為回文數。"""
  if n < 0:
    return False
  if n == 0:
    return True
  digits = floor(log(n,10))+1		#計算n的總位數
  d = digits // 2						#計算迴圈重複次數
  for _ in range(d):
    low = n % 10						#取得最低位數字
    high = n // 10**(digits-1) 	#取得最高位數字
    if low != high:
      return False
    n = n % 10**(digits-1)		#去掉最高位數字
    n = n // 10						#去掉最低位數字
    digits -= 2						#總位數少2
  return True

def palindrome_str(n: int) -> bool:
    """將 n 轉成字串，並與反轉後的字串比較。"""
    s = str(n)
    return s == s[::-1]

def palindrome_two_pointers(n: int) -> bool:
    """使用左右指標由外向內比較 n 的每一對位數。"""
    s = str(n)
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

def palindrome_reverse(n: int) -> bool:
    """反轉 n 的所有位數，再與原數比較。"""
    if n < 0:
        return False
    original, rev = n, 0
    while n > 0:
        rev = rev * 10 + n % 10
        n //= 10
    return original == rev

def palindrome_half(n: int) -> bool:
    """只反轉 n 的後半部位數，再與前半部比較。"""
    # 負數、或結尾是 0 的非零數（如 10、120）一定不是回文
    if n < 0 or (n % 10 == 0 and n != 0):
        return False
    rev = 0
    while n > rev:
        rev = rev * 10 + n % 10
        n //= 10
    # 偶數位：n == rev；奇數位：中間那位留在 rev，要去掉
    return n == rev or n == rev // 10

def palindrome_digits(n: int) -> bool:
    """將 n 的各位數存入串列，並與反向串列比較。"""
    if n < 0:
        return False
    digits = []
    while True:
        digits.append(n % 10)
        n //= 10
        if n == 0:
            break
    return digits == digits[::-1]

def palindrome_recursive(s: str) -> bool:
    if len(s) <= 1:
        return True
    return s[0] == s[-1] and palindrome_recursive(s[1:-1])

if __name__ == "__main__":
    print("請輸入數字 n，程式會用所有方法判斷 n 是否為回文數")
    n = int(input())
    methods = [
        ("palindrome", palindrome),
        ("palindrome_str", palindrome_str),
        ("palindrome_two_pointers", palindrome_two_pointers),
        ("palindrome_reverse", palindrome_reverse),
        ("palindrome_half", palindrome_half),
        ("palindrome_digits", palindrome_digits),
    ]
    for name, check in methods:
        print(f"{name}: {check(n)}")