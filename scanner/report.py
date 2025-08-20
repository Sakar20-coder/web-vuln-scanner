from jinja2 import Environment, FileSystemLoader, select_autoescape
from pathlib import Path

def render_html(data: dict, out_path: str = "report.html") -> str:
    env = Environment(loader=FileSystemLoader("templates"), autoescape=select_autoescape())
    tpl = env.get_template("report.html.j2")
    html = tpl.render(**data)
    Path(out_path).write_text(html, encoding="utf-8")
    return out_path
