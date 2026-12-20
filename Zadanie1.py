def read_data():
    n = int(input("Введите число: "))
    words = input("Строка слов через двоеточие и пробел: ").split(": ")
    return n, words

def check(word, n):
    return len(word) >= n and len(word) % 3 != 0

def make_cap(word):
    return word[0].upper() + word[1:]

def solve(words, n):
    res = []
    for w in words:
        if check(w, n):
            res.append(make_cap(w))
    return " - ".join(res)

def main():
    n, words = read_data()
    print(solve(words, n))

if __name__ == "__main__":
    main()