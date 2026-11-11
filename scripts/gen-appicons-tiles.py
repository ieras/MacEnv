#!/usr/bin/env python3
"""生成 AppIcons/tile/ 下的圆角图块，并同步根 README 的图标墙 HTML。

为什么把圆角轮廓烘焙进图片：GitHub 的 HTML sanitizer 会剥掉 style 属性
（html-pipeline 的 SanitizationFilter 白名单里没有 style），border-radius 在 README 里用不了。
为什么图标墙用百分比宽度的独立 <img>：多张固定像素宽的 <img> 在容器变窄时必然换行；
GitHub 的 markdown 渲染保留 width="9.9%" 这类百分比属性（2026-11-11 用 api.github.com/markdown 实测），
N 个图标每个 99/N %、标签紧挨不留空白，就恒定一行且铺满容器；每个图标仍是独立可点、带独立 alt 的资源。
标签之间一旦有换行，HTML 会生成 inline 空白，窄容器下就会折行 —— 所以每行所有 <img> 写在同一行。

输入  AppIcons/png/<名字>-{light,dark}.png   128×128
输出  AppIcons/tile/<名字>-{light,dark}.png  96×96 逻辑（×2 倍 = 192×192 像素）
      README.md 中 <!-- icons:start --> / <!-- icons:end --> 之间的 HTML

加一个新图标：把渲染好的 png 放进 AppIcons/png/，然后在 ICONS 里加一项，
按 README 的行数调 ICON_ROWS，重跑本脚本（幂等）。

依赖 Pillow：/Users/ieras/.workbuddy-ai/binaries/python/versions/3.13.12/bin/python3
"""
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "AppIcons/png")
OUT = os.path.join(ROOT, "AppIcons/tile")
os.makedirs(OUT, exist_ok=True)

# 顺序对齐 README 图标墙
ICONS = [
    ("nginx", "Nginx"), ("mysql", "MySQL"), ("mariadb", "MariaDB"), ("redis", "Redis"),
    ("postgresql", "PostgreSQL"), ("clickhouse", "ClickHouse"), ("qdrant", "Qdrant"), ("neo4j", "Neo4j"),
    ("rabbitmq", "RabbitMQ"), ("kafka", "Kafka"),
    ("minio", "MinIO"), ("rustfs", "RustFS"),
    ("consul", "Consul"), ("etcd", "etcd"),
    ("php", "PHP"), ("go", "Go"), ("java", "Java"), ("python", "Python"), ("node", "Node"), ("rust", "Rust"),
    ("erlang", "Erlang"),
    ("maven", "Maven"), ("gradle", "Gradle"), ("homebrew", "Homebrew"), ("macports", "MacPorts"),
    ("sdkman", "SDKMAN"), ("nvm", "nvm"), ("fnm", "fnm"),
    ("composer", "Composer"), ("swoole", "Swoole CLI"), ("tools", "环境工具"),
    ("ssl", "SSL 证书"), ("start", "快捷启动"), ("tray", "菜单栏"), ("gvm", "GVM 矢量字标"),
    ("gvm-wordmark-color", "GVM 彩色字标"), ("gvm-wordmark-solid", "GVM 单色字标"), ("gvm-logo", "GVM 渐变原版"),
]

S = 2                     # 像素倍率
CARD_W, CARD_H = 96, 96
CARD_R = 21
STROKE = 1.5
ICON = 52
ICON_Y = 10
LABEL_Y = 70
LABEL_SIZE = 11

FONT = "/System/Library/Fonts/Hiragino Sans GB.ttc"
f_label = ImageFont.truetype(FONT, LABEL_SIZE * S, index=0)

# (后缀, 卡片底, 轮廓色, 标签色)
THEMES = [
    ("light", (255, 255, 255), (127, 195, 255), (60, 60, 67)),
    ("dark", (30, 30, 30), (142, 142, 142), (235, 235, 240)),
]


def p(v):
    return int(round(v * S))


SS = 4                    # 超采样倍率

for suffix, bg, stroke, label_c in THEMES:
    for name, label in ICONS:
        big = (CARD_W * SS, CARD_H * SS)
        # 圆角外透明
        rgb = Image.new("RGB", big, bg)
        ImageDraw.Draw(rgb).rounded_rectangle([0, 0, big[0] - 1, big[1] - 1],
                                              radius=CARD_R * SS, outline=stroke,
                                              width=round(STROKE * SS))
        alpha = Image.new("L", big, 0)
        ImageDraw.Draw(alpha).rounded_rectangle([0, 0, big[0] - 1, big[1] - 1],
                                                radius=CARD_R * SS, fill=255)

        size = (p(CARD_W), p(CARD_H))
        im = rgb.resize(size, Image.LANCZOS)
        im.putalpha(alpha.resize(size, Image.LANCZOS))

        ic = Image.open(f"{SRC}/{name}-{suffix}.png").convert("RGBA").resize((p(ICON), p(ICON)), Image.LANCZOS)
        im.paste(ic, (p((CARD_W - ICON) / 2), p(ICON_Y)), ic)

        ImageDraw.Draw(im, "RGBA").text((p(CARD_W / 2), p(LABEL_Y)), label,
                                        font=f_label, fill=label_c, anchor="ma")

        # FASTOCTREE 保留 alpha
        im.quantize(colors=128, method=Image.FASTOCTREE).save(
            f"{OUT}/{name}-{suffix}.png", optimize=True)

ICON_ROWS = [10, 10, 10, 8]      # 每行图标数，顺序对齐 README 图标墙
assert sum(ICON_ROWS) == len(ICONS)

START = "<!-- icons:start -->"
END = "<!-- icons:end -->"
README = os.path.join(ROOT, "README.md")


def icon_tag(name, label, suffix, width):
    return f'<img src="AppIcons/tile/{name}-{suffix}.png" width="{width}" alt="{label}">'


def wall_html():
    lines = []
    for suffix, title in (("light", "浅色主题 · 蓝色图标"), ("dark", "深色主题 · 白色图标")):
        lines.append(f"<p><strong>{title}</strong></p>")
        offset = 0
        for count in ICON_ROWS:
            width = f"{99 / count:.1f}%"
            tags = "".join(icon_tag(n, l, suffix, width) for n, l in ICONS[offset:offset + count])
            lines.append(f'<div align="center">{tags}</div>')
            offset += count
    return "\n".join(lines)


with open(README, encoding="utf-8") as f:
    text = f.read()
a = text.index(START)
b = text.index(END)
text = text[:a + len(START)] + "\n" + wall_html() + "\n" + text[b:]
with open(README, "w", encoding="utf-8") as f:
    f.write(text)

print(f"wrote {len(ICONS) * len(THEMES)} tiles to {OUT}")
print(f"synced README icon wall: {len(ICONS)} icons x {len(THEMES)} themes, {len(ICON_ROWS)} rows")
