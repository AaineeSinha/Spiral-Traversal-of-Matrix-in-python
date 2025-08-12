r,c=map(int,input().split())
a=[list(map(int,input().split())) for _ in range(r)]
top,bottom,left,right=0,r-1,0,c-1
res=[]
while top<=bottom and left<=right:
    for i in range(left,right+1):res.append(a[top][i])
    top+=1
    for i in range(top,bottom+1):res.append(a[i][right])
    right-=1
    if top<=bottom:
        for i in range(right,left-1,-1):res.append(a[bottom][i])
        bottom-=1
    if left<=right:
        for i in range(bottom,top-1,-1):res.append(a[i][left])
        left+=1
print(*res)
