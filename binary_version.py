for i in range(1, 6):
    for j in range(1, 6):
        product = i * j
        binary = bin(product)[2:]
        print(binary, end="\t")
    print()