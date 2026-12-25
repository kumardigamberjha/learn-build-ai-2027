def string_reverse(str1: str) -> str:
    l1 = list(str1)
    n = len(str1) - 1
    i = 0
    s = ""
    while i < n:
        print("Start; ", f"i {i}", l1[i], f"n: {n}", l1[n])
        l1[i] , l1[n] = l1[n], l1[i] 

        print("After Swap: ", f"i {i}", l1[i], f"n: {n}", l1[n])
        n -= 1
        i += 1

        print("Join: ")

    return "".join(l1)

x = string_reverse("Hello")
print(x)