def timesTable():
    """使用巢狀迴圈逐列印出 1 到 9 的乘法表。"""
    for r in range(1, 10):                # 1 <= r < 10
        for c in range(1, 10):            # 1 <= c < 10
            print("%1dX%1d=%2d" % (r, c, r*c), end=" ")
        print()                               # 換列，給下一個r

timesTable()	

def times_table() -> None:
    """使用 f-string 和巢狀迴圈印出 1 到 9 的乘法表。"""
    for r in range(1, 10):
        for c in range(1, 10):
            print(f"{r}X{c}={r*c:2d}", end=" ")
        print()

# 使用生成式建立每一列，再以換行符號連接並一次印出整張乘法表。
print("\n".join(" ".join(f"{r}X{c}={r*c:2d}" for c in range(1, 10)) for r in range(1, 10)))

def times_table(n: int = 9) -> None:
    """印出 n×n 乘法表，並依 n 和最大乘積調整欄寬。"""
    width = len(str(n * n))            # 最大乘積的位數
    num_w = len(str(n))                # 被乘數的位數
    for r in range(1, n + 1):
        # 右對齊列數、左對齊欄數，並讓乘積欄依最大乘積寬度對齊。
        print(" ".join(
            f"{r:>{num_w}}X{c:<{num_w}}={r*c:>{width}}" for c in range(1, n + 1)
        ))

times_table()      # 9×9
times_table(12)    # 12×12，欄位仍然對齊

def times_table_classic() -> None:
    """以欄數為外層迴圈，印出傳統樣式的 2 到 9 乘法表。"""
    for c in range(1, 10):
        # 每一列固定欄數 c，依序顯示 2 到 9 與 c 的乘積。
        print("  ".join(f"{r}X{c}={r*c:2d}" for r in range(2, 10)))