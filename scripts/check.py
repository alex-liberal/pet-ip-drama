"""Offline preflight for one generator request per row."""
import csv,sys,math
from decimal import Decimal
from pathlib import Path
def check(path):
    seen=set()
    with Path(path).open(encoding='utf-8-sig', newline='') as stream:
        for i,r in enumerate(csv.DictReader(stream),2):
            k=r['id'].strip()
            mode=r['mode'].strip()
            if not k or k in seen or mode not in ('T2VA','I2VA','L2VA','FL2VA','Ref2VA'):
                raise ValueError(f'第{i}行镜号或模式错误')
            seen.add(k)
            for key in ('start','end','source','action','stop','sound'):
                if not r[key].strip():raise ValueError(f'{k} 缺少 {key}')
            if mode!='Ref2VA' and (r['start']!='-',r['end']!='-')!=(mode in ('I2VA','FL2VA'),mode in ('L2VA','FL2VA')):
                raise ValueError(f'{k} 首尾帧与模式冲突')
            if (mode=='Ref2VA')!=(r['source']!='-'):raise ValueError(f'{k} 检查参考素材')
            edit,extra=map(Decimal,(r['edit'],r['extra']))
            if not 1<=extra<=2 or not 0<edit<=20:raise ValueError(f'{k} 检查剪入和余量')
            frames=17*math.ceil((max(4,edit+extra)*24-5)/17)+5
            print(k,frames,round(frames/24,2),'超常规时长，复核或拆镜' if frames>360 else '')
    if not seen:raise ValueError('没有镜头')
if __name__=='__main__':
    try:check(sys.argv[1])
    except (IndexError,KeyError,ValueError,ArithmeticError,OSError,AttributeError) as e:sys.exit('检查未通过 '+str(e))
