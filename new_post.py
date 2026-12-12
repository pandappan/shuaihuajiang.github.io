"""Create a draft. Only the Python standard library is required."""
import argparse, datetime, json, re
from pathlib import Path
p=argparse.ArgumentParser(description="在 posts 下创建一篇 Quarto 草稿")
p.add_argument("slug", help="英文小写短名，例如 at2-review")
p.add_argument("title", help="文章标题")
a=p.parse_args()
if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",a.slug) or not a.title.strip():
    p.error("短名仅用小写英文字母、数字和连接号，标题不能为空")
root=Path(__file__).resolve().parent
s=(root/"_templates/article.qmd").read_text(encoding="utf-8")
s=s.replace("date: DATE","date: "+datetime.date.today().isoformat(),1)
s=s.replace("title: TITLE","title: "+json.dumps(a.title,ensure_ascii=False),1)
folder=root/"posts"/a.slug
try:
    folder.mkdir()
except FileExistsError:
    p.error("该目录已存在，未覆盖任何内容")
(folder/".gitignore").write_text("# local Quarto draft\n*\n",encoding="utf-8")
dest=folder/"index.qmd"
dest.write_text(s,encoding="utf-8")
print(dest)
