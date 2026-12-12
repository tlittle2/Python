def main():
    s = {}
    for i in range(1, int(input()) + 1):
        s[input()] = i

    print("hittade inte nemo :(" if "nemo" not in s.keys() else s["nemo"])

if __name__ == "__main__":
    main()
