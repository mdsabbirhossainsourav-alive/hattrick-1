t = int(input())
for i in range(t):
    balls = input().split() 
    hattrick = False
    for i in range(4):  
        if balls[i] == balls[i+1] == balls[i+2] == 'W':
            hattrick = True
            break
    print("YES" if hattrick else "NO")
