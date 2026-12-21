t=int(input())
for i in range (t): 
    n,h,m=map(int,(input().split())) 
    c=(h*60)+m
    d=[]
    for i in range (n): 
        h1,m1=map(int,(input().split()))
        a=(60*h1)+m1
        d.append((a-c)%1440)
    b=min(d)
    print (b//60, b%60) 



    

