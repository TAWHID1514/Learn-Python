

try:
    s=list(map(int,input().split()))
    sum=sum(s)
    avg=sum/len(s)
    print(avg)
except:
    print("Enter a Valid Input...")