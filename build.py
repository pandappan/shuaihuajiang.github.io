"""Render only the current commit in a temporary directory. Python 3.8+."""
import json, os, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
root=Path(__file__).resolve().parent
os.chdir(root)
def run(*args):
    subprocess.run(args,check=True)
class Links(HTMLParser):
    def __init__(self,page):
        super().__init__()
        self.page=page
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        key={'a':'href','img':'src','script':'src','link':'href','source':'src'}.get(tag)
        if not key or not a.get(key):return
        u=urlsplit(a[key])
        if u.scheme in ('mailto','tel'):return
        if u.scheme in ('http','https') or u.netloc:
            if tag in ('script','img','source') or (tag=='link' and a.get('rel')=='stylesheet'):
                print('外部资源',a[key])
            return
        if not u.path or u.scheme=='data':return
        target=(self.page.parent/unquote(u.path)).resolve()
        if target.is_dir():target=target/'index.html'
        if site not in target.parents or not target.is_file():
            raise ValueError(f'{self.page.relative_to(site)} → {a[key]} 无法在项目子目录访问')
if not (root/'.git').exists():
    sys.exit('请先在项目根目录初始化 Git 并创建首次提交，普通预览可直接用 quarto preview')
if subprocess.check_output(['git','status','--porcelain']):
    sys.exit('工作区有未提交文件。请检查并提交预期的改动后再验证 HEAD。')
out=root/'_publish'
if out.is_symlink() or (out.exists() and not (out/'build-info.txt').is_file()):
    sys.exit('已有未知的 _publish 目录，请先移走')
with tempfile.TemporaryDirectory() as tmp:
    work=Path(tmp)/'src'
    archive=Path(tmp)/'site.zip'
    run('git','archive','--format=zip','-o',str(archive),'HEAD')
    with zipfile.ZipFile(archive) as z:
        for entry in z.infolist():
            p=Path(entry.filename)
            if entry.file_size>=95*1024**2 or p.name.startswith('.env') or p.suffix in ('.key','.pem','.p12') or p.parts[0] in ('_private','_site','_publish') or entry.external_attr>>28==10:
                sys.exit('请检查提交内容 '+entry.filename)
        z.extractall(work)
    os.chdir(work)
    run('quarto','render','--fail-if-warnings')
    site=work/'_site'
    for name in ('index.html','blog.html','notes/index.html','search.json','styles.css'):
        if not (site/name).is_file():sys.exit('缺少 '+name)
    json.loads((site/'search.json').read_text())
    pages=list(site.rglob('*.html'))
    for page in pages:
        Links(page).feed(page.read_text(encoding='utf-8'))
    for f in site.rglob('*'):
        if f.is_symlink() or f.suffix in ('.qmd','.bib','.pem','.key') or f.name.startswith('.env'):
            sys.exit('请检查输出文件 '+str(f))
    os.chdir(root)
    rev=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
    (site/'build-info.txt').write_text(rev+'\n')
    if out.exists():shutil.rmtree(out)
    shutil.copytree(site,out)
    print(f'通过 {len(pages)} 个页面的本地路径检查，提交 {rev[:10]}，输出 _publish/')
