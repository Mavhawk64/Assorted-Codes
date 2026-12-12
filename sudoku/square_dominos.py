for i in range(1, 10):
    for j in range(i + 1, 10):
        if i + j in [1, 4, 9, 16, 25] or j - i in [1, 4, 9, 16, 25]:
            print(i, j)

# 5 [ ] 7 ==> 5 6 7
# 1 5, 2 7, 3 7, 4 5, 5 6, 6 7, 7 8, 7 9
# 6 has to go in the middle of 5 and 7 because it's the only two that match.
