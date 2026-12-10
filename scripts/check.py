# coding: utf-8
"""Offline, advisory comparison. Never rewrite the input."""
import sys,json,re,unicodedata,math
from pathlib import Path
from collections import Counter
from decimal import Decimal
digits=dict(zip('零〇一二两三四五六七八九',[0,0,1,2,2,3,4,5,6,7,8,9]))
units={'十':10,'百':100,'千':1000,'万':10000,'亿':100000000}
cn='零〇一二两三四五六七八九十百千万亿'
num=r'(?:[0-9]+(?:,[0-9]{3})*(?:\.[0-9]+)?(?:万|亿)?|['+cn+']+(?:点[零〇一二三四五六七八九]+)?)'
rx=re.compile(r'(百分之)?('+num+r')(%|毫秒|分钟|小时|秒|天|个月|元|块钱|条|张|个|次|份|页|倍|人|GB/s|GB|MB|TB|GHz|Hz|厘米|公里)?',re.I)
def integer(s):
    for c in '亿万千百十':
        if c in s:
            a,b=s.split(c,1)
            return (integer(a) if a else 1)*units[c]+(integer(b) if b else 0)
    return int(''.join(str(digits[k]) for k in s))
def value(s):
    if s[0].isdigit():
        scale=units.get(s[-1],1)
        x=Decimal(s.rstrip('万亿').replace(',',''))*scale
    else:
        a,_,b=s.partition('点')
        x=Decimal(str(integer(a))+'.'+''.join(str(digits[k]) for k in b))
    return format(x.normalize(),'f')
def numbers(t):
    t=unicodedata.normalize('NFKC',t)
    out=[]
    for m in rx.finditer(t):
        p,n,u=m.groups()
        if n=='一' and not (p or u) and t[m.end():m.end()+1] in list('下样起直定共点些边般遍会旦致'):continue
        key=value(n)+('%' if p else '')+(u or '').lower()
        out.append(dict(key=key,phrase=m[0],context=t[max(0,m.start()-9):m.end()+9]))
    return out
def check(d):
    s,t=d['source'],d['draft']
    if not isinstance(s,str) or not isinstance(t,str) or not t.strip():raise ValueError('需要原始材料和非空成稿')
    def terms(a):
        if not isinstance(a,list) or not all(isinstance(x,str) and x.strip() for x in a):raise ValueError('每组须为非空字符串组成的列表')
        return a
    a,b=numbers(s),numbers(t)
    ca,cb=[Counter(i['key'] for i in z) for z in [a,b]]
    changes={k:[ca[k],cb[k]] for k in sorted(ca.keys()|cb.keys()) if ca[k]!=cb[k]}
    order=[]
    for seq in d.get('ordered',[]):
        pos=0
        for k in terms(seq):
            j=t.find(k,pos)
            if j<0:
                order.append({'sequence':seq,'not_found_in_order':k})
                break
            pos=j+len(k)
    watch=terms(d.get('watch',[]))+['仅限','暂时','可能','内测','预计','最多','至少','未必','不要','还没','合作','广告','这次','保证','全部','免费','亲测']
    count=len(re.findall(r'[一-鿿]|[a-zA-Z]+|[0-9]',unicodedata.normalize('NFKC',t)))
    rates=[float(d['speed'])] if 'speed' in d else [280,220]
    pause=float(d.get('pause',0))
    if not math.isfinite(pause) or pause<0 or any(not math.isfinite(v) or v<=0 for v in rates):raise ValueError('语速须为正数，停顿不能为负数')
    return dict(missing_literal=[x for x in terms(d.get('required',[])) if x not in t],
        order_review=order,qualifier_counts={x:[s.count(x),t.count(x)] for x in dict.fromkeys(watch) if s.count(x)!=t.count(x)},
        number_counts=changes,source_numbers=a,draft_numbers=b,spoken_units=count,assumed_units_per_minute=rates,
        added_pause_seconds=pause,rough_seconds=[round(60*count/v+pause) for v in rates],
        note='仅提示字面变化。数词可能误识别，区间、单位、主语、否定、同义词和步骤依赖需结合原文核对。时长未实测。')
if __name__=='__main__':
    raw=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 and sys.argv[1]!='-' else sys.stdin.buffer.read()
    sys.stdout.buffer.write((json.dumps(check(json.loads(raw.decode('utf-8-sig'))),ensure_ascii=False,indent=2)+'\n').encode())
