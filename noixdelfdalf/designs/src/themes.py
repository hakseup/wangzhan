"""定稿首页（r8）的多套主题色，取自巴黎地铁 RATP 「On aime, on partage」文化海报。
每套主题只改一组颜色变量，版式和字体不变，便于以后做成用户可切换的主题。"""
from poster import PAGES as _P

BASE = _P['r8-P1-final']

# name, fr, band, title, band-text, wall, wall-line, card, line, accent(frames/numbers), label, icon-bg, quick, quick-accent, brand, tile
THEMES = [
    ('t1-peche', 'Pêche · 蜜桃', '#f2c6aa', '#2f7d52', '#282c44', '#dbeadf', '#c3dacb', '#fffdf8', '#282c44', '#e1653a', '#2f7d52', '#e7f0e9', '#282c44', '#f3b48f', '#7a4b2e', (68, 52)),
    ('t2-agrume', 'Agrume · 橙与柠檬', '#ec7a35', '#f4ec8f', '#3a1d10', '#fbf3c9', '#efe19a', '#fffdf3', '#3a1d10', '#a32e1d', '#a32e1d', '#fbeec0', '#3a1d10', '#f4ec8f', '#fff6da', (68, 52)),
    ('t3-ciel', 'Ciel · 天蓝与群青', '#9ccaee', '#2b3a9b', '#1f2759', '#eef2f7', '#d8e1ec', '#ffffff', '#1f2759', '#e8541e', '#2b3a9b', '#e3ecf8', '#2b3a9b', '#ffd24a', '#1f2759', (68, 30)),
    ('t4-citron', 'Citron · 柠檬与覆盆子', '#f7e53b', '#d92f75', '#2a2440', '#f6f3ee', '#e7e1d7', '#ffffff', '#2a2440', '#d92f75', '#d92f75', '#fbe6ef', '#2a2440', '#f7e53b', '#2a2440', (68, 30)),
    ('t5-brique', 'Brique · 砖红与奶油', '#c7342c', '#f8eadb', '#fbefe2', '#f6ede1', '#e8d8c2', '#fffaf3', '#3a2421', '#c7342c', '#c7342c', '#f7e1dc', '#3a2421', '#f3c7a0', '#f8eadb', (68, 52)),
    ('t6-mosaique', 'Mosaïque · 马赛克与孔雀绿', '#1b8576', '#fde8c4', '#fff4e2', '#e5a452', '#cf8a35', '#fffaf1', '#2a221c', '#1b8576', '#1b8576', '#dff0ec', '#2a221c', '#f2b65e', '#fde8c4', (22, 30)),
    ('t7-nuit', 'Nuit · 夜场炭灰与橘', '#2a2826', '#f09a5b', '#efe8de', '#3a3734', '#46423e', '#f6f1e8', '#f6f1e8', '#f09a5b', '#c9622d', '#fbe6d6', '#f09a5b', '#2a2826', '#f6d6b8', (68, 52)),
]


def themed(t):
    key, name, band, title, btext, wall, wline, card, line, acc, lab, icob, qb, qa, brand, (tw, th) = t
    css = f'''<style>
:root{{--peach:{band};--orange:{acc};--deep-orange:{acc}}}
.band{{background:{band}!important}}
.band h1{{color:{title}!important}}
.band .zh,.band .r small,.nav .links a,.nav .links a i{{color:{btext}!important}}
.band .date{{color:{title}!important}}
.nav .links a.on:after{{background:{title}!important}}
.nav .brand b{{color:{brand}!important}}.nav .brand small{{color:{title}!important}}
.nav .search,.nav .me{{background:{card}!important}}.nav .search .hb,.nav .me .hb{{--bc:{btext}!important}}
.wall{{background:linear-gradient({wline} 1.5px,transparent 1.5px) 0 0/{tw}px {th}px,linear-gradient(90deg,{wline} 1.5px,transparent 1.5px) 0 0/{tw}px {th}px,{wall}!important}}
.t{{background:{card}!important}}
.t>.hb:not(.thick){{--bc:{line}!important}}
.hb.thick{{--bc:{acc}!important}}
.t .lab{{--lc:{lab}!important}}
.m .ico{{background:{icob}!important;color:{lab}!important}}
.m .meta em,.ph8 small em,.num,.news small{{color:{acc}!important}}
.dtab .on:after{{background:{acc}!important}}
.quick{{--qb:{qb}!important;--qa:{qa}!important;background:{qb}!important}}
.quick a{{color:{"#2a2826" if key=="t7-nuit" else "#f2ece3"}}}
.quick a{{background:{"#00000014" if key=="t7-nuit" else "#ffffff14"}!important}}
</style>'''
    return BASE.replace('</body>', css + '</body>')


PAGES = {t[0]: themed(t) for t in THEMES}
