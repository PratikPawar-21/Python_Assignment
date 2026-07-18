Square = lambda no : no * no

def main():
    data = [11,12,13,14,15]

    ret = list(map(Square, data))

    print(ret)

if __name__ == "__main__":
    main()