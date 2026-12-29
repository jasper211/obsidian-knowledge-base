"""离线复验一个目录内的产品输入、原件摘要和指定回归题。只读，标准库。"""
import argparse, hashlib, json, re
from pathlib import Path

def require(ok, label):
    if not ok:
        raise ValueError(label)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def run():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--folder",type=Path,default=Path(__file__).resolve().parent)
    parser.add_argument("--archive",type=Path,help="OB_产品PDF_外部存档 根目录")
    parser.add_argument("--cases",type=Path,help="回归记录 JSON")
    args=parser.parse_args()
    products={}
    counts=[0,0,0,0]
    records=read(args.cases) if args.cases else {}
    for file in sorted(args.folder.glob("*_输入.json")):
        bundle=read(file)
        require(bundle['product_count']==len(bundle['products'])==1,file)
        pid,r=next(iter(bundle['products'].items()))
        require(pid==r['product_id'] and pid not in products,pid)
        products[pid]=r
        if records:
            require(sha(file)==records['inputs'][pid],pid+' 输入版本与回归记录不符')
        pages=r['page_evidence']
        docs=r['evidence_index']['documents']
        expected=set()
        require(docs and pages,pid)
        for key,d in docs.items():
            counts[0]+=1
            require(key==d['doc_id'] and d['pdf_pages']>0 and re.fullmatch('[a-f0-9]{64}',d['sha256']),key)
            if args.archive:
                base=args.archive.resolve()
                parts=Path(d['source']).parts
                require(len(parts)>=2 and parts[0]==base.name,key+' 原件目录名不符')
                original=(base/Path(*parts[1:])).resolve()
                require(base in original.parents and sha(original)==d['sha256'],key+' 原件不符')
            for n in range(1,d['pdf_pages']+1):
                k=key+format(n,'02d')
                p=pages[k]
                require(k not in expected and k==p['page_id'] and p['doc_id']==key and p['pdf_page']==n,k)
                require(p['printed'] and p['reading'].strip() and (p['text'].strip() or p['visual_transcription']),k)
                expected.add(k)
        require(expected==set(pages),pid+' 页号集合不一致')
        counts[1]+=len(pages)
        attrs=r['product_attributes']['attributes']
        require(len(set(x['attr_id'] for x in attrs))==len(attrs),pid+' 属性重复')
        for x in [*attrs,*r['features'].values()]:
            refs=x['evidence_ids']
            require(refs and set(refs)<=expected,str(refs))
            counts[2]+=1
        for row in r.get('illustration',{}).get('rows',[]):
            require(row['original_total']-row['guaranteed']-row['non_guaranteed']==row['delta'],row)
    require(products,'没有找到输入文件')
    if records:
        require(set(records['inputs'])==set(products),'回归题和输入不配套')
        for c in records['cases']:
            r=products[c['id']]
            val=r
            for step in c['path'].split('.'):
                val=val[int(step)] if isinstance(val,list) else val[step]
            require(all(x.replace(' ','') in str(val).replace(' ','') for x in c['expected_fragments']),c['question'])
            require(set(c['evidence'])<=set(r['page_evidence']),c['question'])
            counts[3]+=1
    print('通过 | 产品',len(products),'| 文档 %s | 页 %s | 证据字段 %s | 定向题 %s'%tuple(counts),'| 原件哈希', '已核' if args.archive else '未核')

if __name__=='__main__':
    run()
