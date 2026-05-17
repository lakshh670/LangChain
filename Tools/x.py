lst=[[1,0],[0,1]]
s=set()
for x in lst:
    s.add(tuple(sorted(x)))
ans=[]
for u,v in s:
    ans.append([u,v])
print(ans)