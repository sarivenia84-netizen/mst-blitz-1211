import os
import sys
def main():
    os.makedirs('/output',exist_ok=True)
    fn=os.path.join('/input',os.listdir('/input')[0])
    with open(fn,'rb') as f: data=f.read().split()
    n=int(data[0]); m=int(data[1])
    us=list(map(int,data[2::3])); vs=list(map(int,data[3::3])); ws=list(map(int,data[4::3]))
    p=list(range(n)); sz=[1]*n
    total=0; cnt=0; need=n-1
    for i in sorted(range(m),key=ws.__getitem__):
        u=us[i]; v=vs[i]
        while p[u]!=u: p[u]=p[p[u]]; u=p[u]
        while p[v]!=v: p[v]=p[p[v]]; v=p[v]
        if u!=v:
            if sz[u]<sz[v]: u,v=v,u
            p[v]=u; sz[u]+=sz[v]
            total+=ws[i]; cnt+=1
            if cnt==need: break
    out=str(total) if cnt==need else '-1'
    with open('/output/'+os.listdir('/input')[0][:-3]+'.out','w') as f: f.write(out+'\n')
main()