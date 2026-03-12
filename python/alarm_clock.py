h, m = map(int, input().split())
h -= 1
m += 15
if m >= 60:
    m -= 60
    h += 1
if h > 23:
    h = 0
if h < 0:
    h = 23
print(h, m)

#숏코딩
#print(*(divmod((int(input().replace(' ',''))-45)%1440,60))) # (작동 안 할 수 있음)
#h,m=map(int,read().split());print((h-(m<45))%24,(m-45)%60)