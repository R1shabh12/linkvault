import argparse,json
from pathlib import Path
from urllib.parse import urlsplit,urlunsplit


def normalize(url):
    p=urlsplit(url.strip())
    if p.scheme not in ('http','https') or not p.hostname or p.username or p.password: raise ValueError('Enter a valid HTTP or HTTPS URL')
    return urlunsplit((p.scheme.lower(),p.netloc.lower(),p.path.rstrip('/') or '/',p.query,''))


def category(title,url):
    text=(title+' '+url).lower()
    for name,words in [('coding',('github','python','code','developer')),('education',('course','learn','university')),('news',('news','times','journal')),('video',('youtube','video'))]:
        if any(word in text for word in words): return name
    return 'other'


class Vault:
    def __init__(self,path):
        self.path=Path(path); self.items=json.loads(self.path.read_text()) if self.path.exists() else []
    def save(self):
        self.path.parent.mkdir(parents=True,exist_ok=True); self.path.write_text(json.dumps(self.items,indent=2))
    def add(self,url,title):
        url=normalize(url)
        if any(x['url']==url for x in self.items): raise ValueError('Already saved')
        self.items.append(dict(id=max([x['id'] for x in self.items],default=0)+1,url=url,title=title,category=category(title,url))); self.save()
    def search(self,query):
        return [x for x in self.items if query.lower() in ' '.join([x['url'],x['title'],x['category']]).lower()]
    def remove(self,number):
        self.items=[x for x in self.items if x['id']!=number]; self.save()


if __name__=='__main__':
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest='action',required=True)
    a=s.add_parser('add'); a.add_argument('url'); a.add_argument('title'); s.add_parser('list'); s.add_parser('search').add_argument('query'); s.add_parser('remove').add_argument('id',type=int)
    args=p.parse_args(); vault=Vault('local/links.json')
    try:
        if args.action=='add': vault.add(args.url,args.title)
        elif args.action=='remove': vault.remove(args.id)
        else:
            for item in vault.search(getattr(args,'query','')): print(item['id'],item['category'],item['title'],item['url'])
    except ValueError as e: p.error(str(e))
