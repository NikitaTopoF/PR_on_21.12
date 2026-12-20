def read_data():
    s1 = set(map(int, input("Первая строка: ").split()))
    s2 = set(map(int, input("Вторая строка: ").split()))
    s3 = set(map(int, input("Третья строка: ").split()))
    return s1, s2, s3

def solve(s1, s2, s3):
    res = []
    for x in s1:
        if x not in s2 and x not in s3:
            res.append(x)
    avg = sum(res) / len(res) if res else 0 
    return " - ".join(map(str, res)), avg

def main():
    s1, s2, s3 = read_data()
    line, avg = solve(s1, s2, s3)
    print(line)
    print(avg)

if __name__ == "__main__":
    main()