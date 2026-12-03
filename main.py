import os,json,re,difflib as D
n=os.listdir('/input')[0]
e,r=json.load(open('/input/'+n)).values()
q,_,s,b,*_=r.values()
t={*re.findall(r'\w+',q.lower())}-{'on'}
g=(b or{}).get('maxBeliefs',3)>2
o=[]
for v in e:
 x=[*v.values()];a=x[-1];a=[*a.values()]if type(a)==dict else[]
 if len(a)>7:p=(type(a[2])==str and a[2]or'').split('_');A=[y.lower().split()for y in a[3]or[]];P={*p};P.update(*A)
 if g and(not a and'city'in t or len(a)>7 and not any(a[5:8])and a[0]and a[0][0]in s and(t&set(p)or any(map(t.issuperset,A))or any(D.get_close_matches(w,P,3,.9)for w in t-P))):
  o.append(x[0])
os.makedirs('/output',exist_ok=1)
json.dump(o,open('/output/'+n[:-2]+'out','w'))
