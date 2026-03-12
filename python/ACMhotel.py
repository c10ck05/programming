for i in range(int(input())):
    H, w, N = map(int, input().split())
    b = N%H
    w = b == 0
    if w: b = H
    print( b * 100+ N//H + (0 if w else 1))