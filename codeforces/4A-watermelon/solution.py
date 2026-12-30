def solve(w: int) -> str:
    # 2 is even, but it only splits into 1 + 1
    if w > 2 and w % 2 == 0:
        return "YES"
    return "NO"


def main():
    w = int(input())
    print(solve(w))


if __name__ == "__main__":
    main()
