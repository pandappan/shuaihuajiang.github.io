"""Release a new_post.py draft for staging. Does not stage, commit or push."""
import sys, re
from pathlib import Path
if len(sys.argv)!=2 or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',sys.argv[1]):
    sys.exit("用法 python3 ready.py 英文短名")
root=Path(__file__).resolve().parent
folder=root/'posts'/sys.argv[1]
path=folder/'index.qmd'
guard=folder/'.gitignore'
if any(p.is_symlink() for p in (folder,path,guard)) or not path.is_file() or not guard.is_file() or guard.read_text()!="# local Quarto draft\n*\n":
    sys.exit("未找到由 new_post.py 生成的本地草稿，未改动文件")
s=path.read_text(encoding='utf-8')
head,sep,body=s.partition('\n---\n')
if not sep or not head.startswith('---\n') or not re.search('^draft: (true|false)$',head,re.M):
    sys.exit('请保留模板头部的 draft: true 或 draft: false')
head=re.sub('^draft: true$', 'draft: false',head,flags=re.M)
path.write_text(head+sep+body,encoding='utf-8')
guard.unlink()
print('已转为正式文章，尚未提交。请检查正文与附件。')
print('git status --short --untracked-files=all -- posts/'+folder.name)
