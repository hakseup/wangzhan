"""主题色切换的两个入口：① 头像菜单里的快速切换；② 设置页「外观」面板。"""
from common import ic
from fcommon import hb
from news import page, CSS
from learn2 import nav
from themes import THEMES, themed

# ---------------------------------------------------------------- swatch: 左半抬头色、右半标题色，下面一条背景色
def sw(t, size=40, on=False):
    band, title, wall = t[2], t[3], t[5]
    ring = f'<i class="ring"></i>' if on else ''
    return f'<span class="sw" style="width:{size}px;height:{size}px;background:linear-gradient(135deg,{band} 0 50%,{title} 50% 100%)">{ring}</span>'

SW_CSS = '''
.sw{position:relative;display:inline-block;border-radius:50%;box-shadow:inset 0 0 0 1.5px #00000014;flex-shrink:0}
.sw .ring{position:absolute;inset:-5px;border-radius:50%;border:2px solid var(--navy)}
'''

# ====================================================================== 1 · 头像菜单（快速切换）
menu = f'''<style>{SW_CSS}
.dim{{position:absolute;inset:0;background:#28264412;z-index:8}}
.menu{{position:absolute;right:64px;top:68px;width:340px;background:#fffdf8;border-radius:20px;box-shadow:0 22px 50px #28264430;z-index:9;padding:18px 20px;font-family:var(--sans);color:#282c44}}
.menu .u{{display:flex;gap:12px;align-items:center;padding-bottom:14px;border-bottom:1px dashed #e4ddd2}}
.menu .u .av{{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:#f6e5ad;font-family:Journal,cursive;font-weight:700;font-size:18px}}
.menu .u b{{display:block;font-size:15px}}.menu .u small{{font-size:12px;color:#7d7f90}}
.menu a.it{{display:flex;align-items:center;gap:10px;padding:9px 4px;font-size:14px;color:#4d5068}}
.menu .ap{{margin:8px 0 6px;padding:14px 0;border-top:1px dashed #e4ddd2;border-bottom:1px dashed #e4ddd2}}
.menu .ap .h{{display:flex;align-items:baseline;justify-content:space-between}}
.menu .ap .h b{{font-family:Journal,cursive;font-size:16px;color:#e1653a}}.menu .ap .h span{{font-size:13px}}
.menu .sws{{display:flex;gap:11px;margin:14px 2px 10px;flex-wrap:wrap}}
.menu .cur{{font-size:12.5px;color:#7d7f90}}.menu .cur b{{color:#282c44;font-weight:500}}
.menu .tg{{display:flex;align-items:center;justify-content:space-between;margin-top:12px;font-size:13px}}
.menu .sw2{{width:38px;height:22px;border-radius:20px;background:#2f7d52;position:relative}}.menu .sw2:after{{content:'';position:absolute;right:3px;top:3px;width:16px;height:16px;border-radius:50%;background:#fff}}
.menu .more{{display:block;font-size:12.5px;color:#7d7f90;margin-top:10px}}
.menu .arrow{{position:absolute;right:16px;top:-7px;width:14px;height:14px;background:#fffdf8;transform:rotate(45deg)}}
.nav .me{{box-shadow:0 0 0 3px #e1653a}}
</style>
<div class="dim"></div>
<div class="menu"><i class="arrow"></i>
<div class="u"><span class="av">M</span><div><b>Maison Noix 用户</b><small>目标 DALF C1 · 学习 12 天</small></div></div>
<a class="it">{ic('user',15)} 个人资料</a><a class="it">{ic('note',15)} 我的生词本</a><a class="it">{ic('bookmark',15)} 我的收藏</a>
<div class="ap"><div class="h"><b>Apparence</b><span>外观 · 主题色</span></div>
<div class="sws">{''.join(sw(t, 30, i == 0) for i, t in enumerate(THEMES))}</div>
<div class="cur">当前：<b>Pêche · 蜜桃</b>　点一下立刻换色</div>
<div class="tg"><span>晚上自动切换到 Nuit 夜间主题</span><span class="sw2"></span></div>
<a class="more">更多外观设置 ›</a></div>
<a class="it">{ic('download',15)} 学习备份</a><a class="it" style="color:#7d7f90">退出登录</a></div>'''
home_menu = themed(THEMES[0]).replace('</body>', menu + '</body>')

# ====================================================================== 2 · 设置页「外观」
desc = {'t1-peche': '默认主题，温柔的蜜桃和墨绿', 't2-agrume': '活力的橙色和柠檬黄', 't3-ciel': '清爽的天蓝和群青', 't4-citron': '柔和的柠檬黄和覆盆子红',
        't5-brique': '复古的砖红和奶油色', 't6-mosaique': '巴黎地铁站的橙色马赛克墙', 't7-nuit': '深色，适合晚上阅读'}


def mini(t, on):
    key, name, band, title, btext, wall, wline, card, line, acc, lab, icob, qb, qa, brand, (tw, th) = t
    fr, zh = name.split(' · ')
    chk = f'<span class="ck">{ic("check",13)}</span>' if on else ''
    return f'''<div class="tc{" on" if on else ""}">
<div class="pv"><div class="pb" style="background:{band}"><i style="background:{title};width:46%"></i><i style="background:{btext};width:28%;height:4px;opacity:.6"></i></div>
<div class="pw" style="background:linear-gradient({wline} 1px,transparent 1px) 0 0/{tw//3}px {th//3}px,linear-gradient(90deg,{wline} 1px,transparent 1px) 0 0/{tw//3}px {th//3}px,{wall}">
<span class="c1" style="background:{card};border-color:{line}"><i style="background:{acc}"></i></span><span class="c2" style="background:{card};border-color:{line}"><i style="background:{lab}"></i></span><span class="q" style="background:{qb}"></span></div></div>
<div class="nm"><b class="fr">{fr}</b><span class="zh-t">{zh}</span></div><p class="sub">{desc[key]}</p>{chk}{hb("var(--orange)","thick") if on else hb()}</div>'''


cards = ''.join(mini(t, i == 0) for i, t in enumerate(THEMES))
side = ''.join(f'<a class="{"on" if l == "外观" else ""}">{ic(i,15)}{l}{hb("var(--orange)") if l == "外观" else ""}</a>' for i, l in
               [('user', '个人资料'), ('shield', '账号与安全'), ('sun', '外观'), ('book', '阅读偏好'), ('bell', '通知'), ('download', '学习备份')])
settings = page('设置 · 外观', f'''
<div class="band" style="padding-bottom:22px">{nav(on=-1)}<div class="head"><div><span class="k">Réglages · 设置</span><h1 style="font-size:46px">À votre goût.</h1><div class="zh">换一套你喜欢的颜色，整个网站立刻跟着变。</div></div>
<div class="r"><small>设置会同步到你登录的所有设备</small></div></div></div>
<div class="wall"><div class="gs">
<aside class="card sn">{hb()}{side}</aside>
<section class="card">{hb()}
<div class="sh2"><div><span class="lab" style="--lc:var(--orange)">Apparence · 外观</span><h2 class="h2">主题色</h2><p class="sub">灵感来自巴黎地铁站里的文化海报。选中后立即生效。</p></div><span class="cap2" style="margin-left:auto">共 7 套</span></div>
<div class="tcs">{cards}</div>
<div class="opt"><div class="oh"><b class="zh-t">夜间模式</b><span class="sub">晚上读文章时不刺眼</span></div>
<div class="rd">{''.join(f'<label class="{"on" if i==1 else ""}"><i></i>{t}</label>' for i,t in enumerate(['始终使用当前主题','晚上 19:00 – 早上 7:00 自动切到 Nuit','跟随手机 / 电脑的深色模式']))}</div></div>
<div class="opt"><div class="oh"><b class="zh-t">阅读页背景</b><span class="sub">只影响文章和题目页面</span></div>
<div class="rd">{''.join(f'<label class="{"on" if i==0 else ""}"><i></i>{t}</label>' for i,t in enumerate(['跟随主题','纸张米色','纯白']))}</div></div>
</section></div></div>''', CSS + '''
.cap2{font-family:var(--zh);font-size:12px;color:var(--soft)}
.gs{display:grid;grid-template-columns:260px 1fr;gap:22px;align-items:start}
.sn{padding:16px 14px;display:flex;flex-direction:column;gap:2px}
.sn a{position:relative;display:flex;align-items:center;gap:10px;padding:11px 14px;border-radius:12px;font-family:var(--zh);font-size:15px;color:var(--ink2)}
.sn a.on{background:#fdf1e6;color:var(--navy)}
.sh2{display:flex;align-items:flex-end;margin-bottom:16px}
.tcs{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.tc{position:relative;border-radius:18px;padding:12px 12px 14px;background:var(--paper)}
.tc.on{background:#fff8f1}
.pv{border-radius:12px;overflow:hidden;box-shadow:inset 0 0 0 1px #00000010}
.pb{height:46px;padding:10px 12px;display:flex;flex-direction:column;gap:5px}.pb i{display:block;height:8px;border-radius:4px}
.pw{height:84px;padding:10px 12px;display:grid;grid-template-columns:1fr 1.6fr;grid-template-rows:1fr 12px;gap:6px}
.pw span{border-radius:7px;border:1.5px solid;display:flex;align-items:flex-end;padding:5px}.pw span i{display:block;width:60%;height:5px;border-radius:3px}
.pw .q{grid-column:1/-1;border:0;border-radius:4px}
.nm{display:flex;align-items:baseline;gap:8px;margin:10px 2px 2px}.nm b{font-size:17px}.nm .zh-t{font-size:13px}
.tc .sub{margin:0 2px;font-size:12px}
.ck{position:absolute;right:-6px;top:-8px;width:26px;height:26px;border-radius:50%;background:var(--orange);color:#fff;display:grid;place-items:center;z-index:2}
.opt{display:grid;grid-template-columns:240px 1fr;gap:20px;align-items:center;margin-top:22px;padding-top:18px;border-top:1px dashed var(--rule)}
.oh b{display:block;font-size:16px;color:var(--navy);font-weight:400}.oh .sub{font-size:12.5px}
.rd{display:flex;gap:12px;flex-wrap:wrap}
.rd label{display:flex;align-items:center;gap:8px;height:38px;padding:0 16px;border-radius:30px;background:var(--cream);font-family:var(--zh);font-size:13.5px;color:var(--ink2)}
.rd label i{width:14px;height:14px;border-radius:50%;border:1.5px solid var(--soft)}
.rd label.on{background:#fdf1e6;color:var(--navy)}.rd label.on i{border:4.5px solid var(--orange)}''')

PAGES = {'u1-theme-menu': home_menu, 'u2-theme-settings': settings}
