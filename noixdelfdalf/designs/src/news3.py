"""法国新闻 · 完整页面（第三版）。按文章形式组织：Récits 长文 / Brèves 短讯 / Petites histoires 生活小事 / À écouter 音频。
不强调更新频率、不打卡；学习内容（本文表达 / 小知识 / 读后一问）在每个详情页末尾折叠。"""
from common import ic
from fcommon import hb
from news import page, nav
from news2 import CSS2, SAMPLE, article as ARTICLE_V2

PA = 'url(../assets/paris-haze.png)'
AR = 'url(../assets/arc-haze.png)'

TABS = [('全部', '', None), ('长文', 'Récits', 24), ('短讯', 'Brèves', 86), ('生活小事', 'Petites histoires', 31), ('音频', 'À écouter', 18)]

KIT = CSS2 + '''
.band .head{align-items:flex-end}
.ftabs{display:flex;gap:6px;padding:16px 64px 0}
.ftabs a{display:flex;align-items:baseline;gap:6px;height:36px;padding:0 16px;border-radius:30px;font-family:var(--zh);font-size:14px;color:var(--ink2);position:relative;align-items:center}
.ftabs a i{font-style:normal;font-family:var(--fr);font-weight:700;font-size:13px;color:var(--soft)}
.ftabs a b{font-family:var(--fr);font-weight:700;font-size:12px;color:var(--orange)}
.ftabs a.on{background:var(--navy);color:var(--cream)}.ftabs a.on i{color:#cfd0dc}.ftabs a.on b{color:#f3b48f}
.ftabs .rt{margin-left:auto;display:flex;gap:10px;align-items:center}
.qk{display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 14px;border-radius:30px;position:relative;font-family:var(--zh);font-size:13px;background:var(--paper)}
.sb2{display:flex;align-items:center;gap:8px;height:36px;width:250px;padding:0 14px;border-radius:30px;position:relative;font-size:12.5px;color:var(--soft);background:var(--paper)}
.sec{margin-top:30px}.sh{display:flex;align-items:baseline;gap:12px;margin-bottom:14px}
.fold{display:flex;align-items:center;gap:12px;padding:16px 0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);margin-top:26px}
.fold .fr{font-size:18px;color:var(--green)}.fold .zh-t{font-size:15px;color:var(--navy)}
.pa{margin-bottom:20px}.pa .f{font-size:19px;line-height:1.8}.pa .z{font-size:15px;line-height:1.85;margin-top:3px;color:#8a8794}
.x{border-bottom:1.5px dashed #d79a7c}
.bar2{display:flex;align-items:center;gap:18px;padding-bottom:14px;margin-bottom:20px;border-bottom:1px dashed var(--rule)}
.bar2 .tl{display:flex;gap:5px;align-items:center;font-family:var(--zh);font-size:13px;color:var(--ink2)}
.nav2{display:flex;justify-content:space-between;margin-top:22px;gap:18px}
.nv{flex:1;padding:14px 18px;border-radius:16px;background:var(--cream)}.nv small{font-family:var(--zh);font-size:12px;color:var(--soft)}.nv b{display:block;font-weight:400;font-family:var(--serif);font-size:16px;margin-top:2px}
.nv.r{text-align:right}
.pg{display:flex;justify-content:center;gap:8px;margin-top:26px}
.pg a{min-width:38px;height:38px;border-radius:50%;display:grid;place-items:center;font-family:var(--fr);font-weight:700;font-size:15px;color:var(--ink2);position:relative;background:var(--paper)}
.pg a.on{background:var(--navy);color:var(--cream)}
.foot{margin-top:0;padding:26px 64px;background:#3a2c37;color:#e6d8e0;display:flex;align-items:center;gap:40px}
.foot .fr{color:#f3cf86;font-size:20px}.foot nav{display:flex;gap:26px;font-family:var(--zh);font-size:13px}.foot small{margin-left:auto;font-size:12px;color:#bfa9b8}
'''


def band(k, h1, zh, on, right='', h1size=50, tabs=True):
    tb = ''
    if tabs:
        items = ''.join(f'<a class="{"on" if i == on else ""}">{z}{f" <i>{f}</i>" if f else ""}{f" <b>{n}</b>" if n else ""}{"" if i == on else hb()}</a>' for i, (z, f, n) in enumerate(TABS))
        tb = f'<div class="ftabs">{items}<div class="rt"><span class="sb2">{ic("search",13)}搜索文章、地名、词语{hb()}</span><span class="qk">{ic("bookmark",13)} 收藏 <b class="fr num">12</b>{hb()}</span></div></div>'
    return f'''<div class="band">{nav()}<div class="head"><div><span class="k">{k}</span><h1 style="font-size:{h1size}px">{h1}</h1><div class="zh">{zh}</div></div><div class="r">{right}</div></div>{tb}</div>'''


def fold(n_exp=4, open_label='展开 ▾'):
    return f'<div class="fold"><span class="fr">Pour aller plus loin</span><span class="zh-t">顺便学点法语</span><span class="cap2" style="margin-left:auto">本文表达 {n_exp} · 小知识 · 读后一问　{open_label}</span></div>'


def pairs(ps):
    return ''.join(f'<div class="pa"><p class="fr-t f">{f}</p><p class="zh-t z">{z}</p></div>' for f, z in ps)


FOOT = '<div class="foot"><span class="fr">Maison Noix</span><nav><span>关于我们</span><span>投稿与纠错</span><span>新闻来源说明</span><span>联系我们</span></nav><small>文章为编辑整理的中法对照读物，图片与内容版权归原作者</small></div>'


def frame(img, h, extra=''):
    return f'<div class="frm" style="--img:{img};height:{h}px{extra}"><div class="img"></div>{hb("var(--orange)","thick")}</div>'


# ====================================================================== 1 · 板块首页（完善版）
side = [('短讯', 'Paris : les patinoires d’hiver ouvrent leurs portes', '巴黎冬季溜冰场陆续开放', '1 分钟', f'{PA} 80% 70%/300%'),
        ('长文', 'Pourquoi les Français aiment tant les marchés', '法国人为什么这么爱逛集市', '10 分钟', f'{AR} 15% 95%/300%'),
        ('音频', 'Une rue, une histoire : la rue Mouffetard', '一条街，一段故事', '8 分钟', f'{AR} 60% 85%/300%')]
sd = ''.join(f'''<div class="si">{frame(img, 104, ';width:140px;flex-shrink:0')}<div><span class="fmt">{t}</span><h4 class="fr-t">{f}</h4><div class="zh-t" style="font-size:13.5px">{z}</div><span class="cap2">{m}</span></div></div>''' for t, f, z, m, img in side)
brv = [('Paris : les patinoires d’hiver ouvrent leurs portes', '巴黎冬季溜冰场陆续开放'), ('La galette des rois arrive déjà en boulangerie', '国王饼已经悄悄上架'),
       ('Vacances de Noël : les gares s’attendent à une forte affluence', '圣诞假期，火车站预计客流高峰'), ('Météo : un froid sec attendu ce week-end', '周末将迎来干冷天气')]
bl = ''.join(f'<div class="bv"><span class="dot"></span><div><b class="fr-t">{f}</b><span class="zh-t">{z}</span></div></div>' for f, z in brv)
stories = [('La bise : combien, et où ?', '贴面礼：亲几下？各地不一样'), ('On ne dit pas « bon appétit » partout', '“祝你胃口好”不是哪里都能说'),
           ('Le dimanche, presque tout est fermé', '周日，几乎所有店都关门'), ('Pourquoi le café est moins cher au comptoir', '为什么在吧台喝咖啡更便宜')]
st = ''.join(f'<div class="ph2"><span class="q fr">«</span><b class="fr-t">{f}</b><span class="zh-t">{z}</span><span class="cap2" style="margin-top:auto">1 分钟读完</span>{hb()}</div>' for f, z in stories)
recits = [('Une journée dans un café de quartier', '街角咖啡馆的一天', '9 分钟', f'{AR} 5% 98%/240%'),
          ('Montmartre, loin des touristes', '远离游客的蒙马特', '8 分钟', f'{PA} 85% 25%/230%'),
          ('Les jardins partagés de Paris', '巴黎的共享菜园', '7 分钟', f'{PA} 10% 85%/260%')]
rc = ''.join(f'<div class="fc">{frame(img, 180)}<span class="fmt" style="margin:12px 4px 0">长文 · {m}</span><h4 class="fr-t">{f}</h4><div class="zh-t" style="margin:0 4px;font-size:14px">{z}</div></div>' for f, z, m, img in recits)
home = page('法国新闻 · 首页', band('Actualités · 法国新闻', 'La France, en douceur.', '慢慢读懂法国：新闻、生活小事和一点法国人的日常。', 0, '<small>每篇都可以切换中法对照、听朗读</small>') + f'''
<div class="wall">
<div class="g1"><article class="card lead">{hb()}{frame(PA + ' 40% 55%/cover', 400)}
<div class="lt"><div style="display:flex;justify-content:space-between;align-items:center"><span class="fmt">长文 · Récit</span>{SAMPLE}</div>
<h2 class="fr-t">À Strasbourg, le marché de Noël ouvre ses chalets</h2><div class="zh-t" style="font-size:18px">斯特拉斯堡圣诞集市开张</div>
<p class="fr-t chap">Plus de trois cents chalets s’installent au pied de la cathédrale, entre vin chaud et bredele.</p>
<div class="ft"><span class="cap2">4 分钟 · 可听朗读</span><a class="chipb on" style="margin-left:auto">开始阅读 {ic('arrow',12)}</a></div></div></article>
<aside class="card side">{hb()}<span class="lab" style="--lc:var(--navy)">À lire aussi · 也可以读读</span>{sd}</aside></div>
<section class="sec g3"><div class="card bvs">{hb()}<div class="sh"><span class="lab" style="--lc:var(--blue)">Brèves · 短讯</span><span class="sub">一两分钟读完的小新闻</span><a class="cap2" style="margin-left:auto">全部短讯 ›</a></div>{bl}</div>
<div><div class="sh"><span class="lab" style="--lc:var(--red)">Petites histoires · 生活小事</span><span class="sub">在法国生活的小事</span><a class="cap2" style="margin-left:auto">全部 ›</a></div><div class="phs">{st}</div></div></section>
<section class="sec g2"><div><div class="sh"><span class="lab" style="--lc:var(--orange)">Récits · 长文</span><span class="sub">慢慢读的故事和报道</span><a class="cap2" style="margin-left:auto">全部长文 ›</a></div><div class="fds">{rc}</div></div>
<aside class="card au2">{hb()}<span class="lab" style="--lc:var(--plum)">À écouter · 听一听</span>
{''.join(f'<div class="au"><span class="pb">{ic("play",14)}</span><div><b class="fr-t">{a}</b><small>{b}</small></div><span class="cap2">{c}</span></div>' for a,b,c in [('Une rue, une histoire : la rue Mouffetard','一条街，一段故事','8 分钟'),('Ce que disent les cloches de Notre-Dame','圣母院的钟声','6 分钟'),('Le marché d’Aligre, un samedi matin','阿里格尔集市的周六早晨','5 分钟')])}
<a class="cap2" style="display:block;margin-top:10px">全部音频 ›</a></aside></section>
</div>{FOOT}''', KIT + '''
.g1{display:grid;grid-template-columns:1fr 440px;gap:22px}
.lead{display:grid;grid-template-columns:1.05fr 1fr;gap:30px;padding:22px}
.lt{display:flex;flex-direction:column;padding:10px 8px 6px 0}.lt h2{font-size:34px;font-weight:400;line-height:1.22;margin:14px 0 6px}
.chap{font-size:17px;line-height:1.75;margin-top:16px;color:var(--ink2)}.lt .ft{margin-top:auto;display:flex;gap:16px;align-items:center}
.side{padding:22px 24px}.si{display:flex;gap:16px;padding:14px 0;border-bottom:1px dashed var(--rule)}.si:last-child{border:0;padding-bottom:0}
.si h4{font-weight:400;font-size:16px;line-height:1.35;margin:2px 0}
.g3{display:grid;grid-template-columns:520px 1fr;gap:22px;align-items:start}
.bvs{padding:22px 26px}.bv{display:flex;gap:14px;padding:11px 0;border-bottom:1px dashed var(--rule)}.bv:last-child{border:0}
.bv .dot{width:7px;height:7px;border-radius:50%;background:var(--blue);margin-top:9px;flex-shrink:0}.bv b{display:block;font-weight:400;font-size:16px}.bv .zh-t{font-size:13.5px}
.phs{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.ph2{position:relative;display:flex;flex-direction:column;gap:6px;min-height:138px;padding:16px 20px;border-radius:18px;background:var(--paper)}
.ph2 .q{font-size:32px;line-height:.6;color:var(--orange);height:16px}.ph2 b{font-weight:400;font-size:17px;line-height:1.35}.ph2 .zh-t{font-size:13.5px}
.g2{display:grid;grid-template-columns:1fr 420px;gap:22px;align-items:start}
.fds{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.fc{display:flex;flex-direction:column;background:var(--paper);border-radius:20px;padding:12px 12px 18px}.fc h4{font-weight:400;font-size:18px;line-height:1.3;margin:2px 4px}
.au2{padding:22px 24px;margin-top:38px}.au{display:flex;align-items:center;gap:12px;padding:12px 0;border-bottom:1px dashed var(--rule)}
.au .pb{width:38px;height:38px;border-radius:50%;background:var(--navy);color:var(--cream);display:grid;place-items:center;flex-shrink:0}
.au b{display:block;font-weight:400;font-size:15px}.au small{font-size:12px;color:var(--soft)}.au .cap2{margin-left:auto;white-space:nowrap}''')

# ====================================================================== 2 · 长文列表
rl = [('Pourquoi les Français aiment tant les marchés', '法国人为什么这么爱逛集市', '10 分钟', f'{AR} 15% 95%/cover', '从周日早上的菜市场说起：讨价还价、试吃奶酪，还有摊主记得你的名字。'),
      ('Une journée dans un café de quartier', '街角咖啡馆的一天', '9 分钟', f'{AR} 5% 98%/240%', '从早上七点第一杯浓缩，到深夜最后一杯红酒。'),
      ('Montmartre, loin des touristes', '远离游客的蒙马特', '8 分钟', f'{PA} 85% 25%/230%', '绕过圣心堂前的人群，山坡另一边是葡萄园和安静的小巷。'),
      ('Les jardins partagés de Paris', '巴黎的共享菜园', '7 分钟', f'{PA} 10% 85%/260%', '楼顶、铁路边、学校后院，巴黎人在城市缝隙里种菜。'),
      ('À Marseille, le savon se fait encore à l’ancienne', '马赛皂，还是老办法做', '8 分钟', f'{AR} 98% 70%/260%', '大锅熬煮十几天，一块香皂背后的手艺。'),
      ('Pourquoi les Français dînent si tard', '法国人为什么晚饭吃得这么晚', '6 分钟', f'{AR} 25% 100%/230%', '晚上八点半才开饭？apéro 是关键。')]
big = rl[0]
grid = ''.join(f'<div class="fc">{frame(img, 190)}<span class="fmt" style="margin:12px 4px 0">{m}</span><h4 class="fr-t">{f}</h4><div class="zh-t" style="margin:0 4px;font-size:14px">{z}</div><p class="sub" style="margin:8px 4px 0;line-height:1.7">{d}</p></div>' for f, z, m, img, d in rl[1:])
recits_list = page('法国新闻 · 长文', band('Actualités › Récits', 'Les récits.', '慢慢读的故事和报道。每篇都能切换中法对照，也能听朗读。', 1, '<small>共 24 篇</small>', 46) + f'''
<div class="wall">
<div class="tb"><span class="sub">排序</span><span class="mode">{''.join(f'<a class="{"on" if i==0 else ""}">{t}</a>' for i,t in enumerate(['最新','读的人最多','篇幅较短']))}{hb()}</span>{SAMPLE}</div>
<article class="card big">{hb()}{frame(big[3], 330)}<div><span class="fmt">长文 · {big[2]}</span><h2 class="fr-t">{big[0]}</h2><div class="zh-t" style="font-size:18px">{big[1]}</div><p class="fr-t chap">Le dimanche matin, on y va pour les légumes, mais on y reste pour le reste : goûter un fromage, discuter avec le maraîcher…</p><p class="zh-t" style="font-size:14px;line-height:1.8">{big[4]}</p>
<a class="chipb on" style="margin-top:16px">开始阅读 {ic('arrow',12)}</a></div></article>
<div class="fds">{grid}</div>
<div class="pg"><a class="on">1</a><a>2{hb()}</a><a>3{hb()}</a><a>4{hb()}</a><a>›{hb()}</a></div>
</div>{FOOT}''', KIT + '''
.tb{display:flex;align-items:center;gap:12px;margin-bottom:18px}.tb .tag{margin-left:auto}.tb .mode a{font-size:12.5px!important}
.big{display:grid;grid-template-columns:1.1fr 1fr;gap:34px;padding:22px}
.big h2{font-size:34px;font-weight:400;line-height:1.22;margin:12px 0 6px}.chap{font-size:17px;line-height:1.75;margin-top:14px;color:var(--ink2)}
.fds{display:grid;grid-template-columns:repeat(5,1fr);gap:18px;margin-top:22px}
.fc{display:flex;flex-direction:column;background:var(--paper);border-radius:20px;padding:12px 12px 18px}.fc h4{font-weight:400;font-size:17px;line-height:1.3;margin:2px 4px}''')

# ====================================================================== 3 · 长文文章页（沿用第二版，抬头加形式标签）
article = ARTICLE_V2.replace('<div class="band" style="padding-bottom:16px">', '<div class="band" style="padding-bottom:16px" data-v="3">', 1)

# ====================================================================== 4 · 短讯列表
groups = [('17 déc.', [('Paris : les patinoires d’hiver ouvrent leurs portes', '巴黎冬季溜冰场陆续开放', 'Comme chaque hiver, plusieurs patinoires temporaires s’installent dans la capitale. L’entrée est souvent gratuite.', '和每年冬天一样，巴黎多处临时溜冰场开放，很多不收门票。'),
                       ('La galette des rois arrive déjà en boulangerie', '国王饼已经悄悄上架', '', ''),
                       ('Vacances de Noël : les gares s’attendent à une forte affluence', '圣诞假期，火车站预计客流高峰', '', '')]),
          ('15 déc.', [('Météo : un froid sec attendu ce week-end', '周末将迎来干冷天气', '', ''), ('Les sapins de Noël se vendent plus tôt cette année', '圣诞树今年卖得更早', '', '')]),
          ('12 déc.', [('Lyon : les illuminations attirent les promeneurs', '里昂灯光吸引了散步的人们', '', ''), ('La Poste : derniers jours pour envoyer ses colis', '邮局：寄圣诞包裹的最后几天', '', '')])]
gh = ''
for d, items in groups:
    gh += f'<div class="dg"><span class="fr num">{d}</span></div>'
    for f, z, ef, ez in items:
        ex = f'<div class="exp"><p class="fr-t">{ef}</p><p class="zh-t">{ez}</p><a class="cap2">读全文 ›</a></div>' if ef else ''
        gh += f'<div class="bi2{" open" if ef else ""}"><div class="top"><div><b class="fr-t">{f}</b><span class="zh-t">{z}</span></div><span class="cap2">1 分钟</span><span class="tg">{ic("chevd",14)}</span></div>{ex}</div>'
breves_list = page('法国新闻 · 短讯', band('Actualités › Brèves', 'Les brèves.', '一两分钟读完的小新闻。标题下就是中文，点开能看摘要。', 2, '<small>共 86 条</small>', 46) + f'''
<div class="wall"><div class="gb"><section class="card">{hb()}<div style="display:flex;justify-content:flex-end">{SAMPLE}</div>{gh}<div style="display:flex;justify-content:center;margin-top:18px"><a class="chipb">更早的短讯 ›{hb()}</a></div></section>
<aside class="sd"><div class="card">{hb()}<span class="lab" style="--lc:var(--blue)">C’est quoi, une brève ?</span><p class="zh-t" style="font-size:14px;line-height:1.85;margin-top:6px;color:var(--navy)">法语里 <b class="fr-t">brève</b> 是“短讯”，几句话讲清一件事。适合通勤路上、排队时顺手读一条。</p></div>
<div class="card">{hb()}<span class="lab" style="--lc:var(--navy)">Par mois · 按月份</span>{''.join(f'<div class="mo2"><span class="fr-t">{m}</span><span class="cap2">{n} 条</span></div>' for m,n in [('décembre 2026','14'),('novembre 2026','22'),('octobre 2026','19'),('septembre 2026','17')])}</div></aside></div></div>{FOOT}''', KIT + '''
.gb{display:grid;grid-template-columns:1fr 360px;gap:22px;align-items:start}
.dg{margin:18px 0 4px;padding-bottom:6px;border-bottom:1.5px solid var(--navy)}.dg .num{font-size:20px}
.bi2{border-bottom:1px dashed var(--rule)}
.bi2 .top{display:flex;align-items:center;gap:16px;padding:14px 4px}.bi2 .top>div{flex:1}
.bi2 b{display:block;font-weight:400;font-size:18px}.bi2 .zh-t{font-size:14px}.bi2 .tg{color:var(--soft)}
.bi2.open .tg{transform:rotate(180deg);color:var(--orange)}
.exp{padding:0 4px 16px 4px;margin-left:0}.exp p.fr-t{font-size:16px;line-height:1.75}.exp p.zh-t{font-size:14px;line-height:1.8;color:#8a8794;margin:2px 0 6px}
.sd{display:flex;flex-direction:column;gap:20px}
.mo2{display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px dashed var(--rule)}.mo2 .fr-t{font-size:15px}''')

# ====================================================================== 5 · 短讯详情
brev_text = [('Comme chaque hiver, plusieurs patinoires temporaires s’installent dans la capitale, du parvis de l’Hôtel de Ville au <span class="x">Grand Palais</span>.', '和每年冬天一样，巴黎多处临时溜冰场开放，从市政厅前广场到大皇宫。'),
             ('L’entrée est souvent gratuite, mais il faut <span class="x">louer des patins</span> sur place.', '很多溜冰场不收门票，但冰鞋需要现场租。'),
             ('Conseil des habitués : venir <span class="x">en fin de matinée</span>, quand il y a moins de monde.', '常客的建议：上午晚些时候来，人比较少。')]
breve = page('法国新闻 · 短讯', band('Actualités › Brèves › 17 déc.', '', '', 0, '', 0, tabs=False).replace('<h1 style="font-size:0px"></h1><div class="zh"></div>', '') + f'''
<div class="wall"><div class="paper">{hb()}
<div class="bar2"><span class="mode"><a>法文</a><a class="on">中法对照</a>{hb()}</span><span class="tl">{ic('play',12)} 听朗读</span><span class="tl">{ic('bookmark',13)} 收藏</span><span style="margin-left:auto">{SAMPLE}</span></div>
<span class="fmt">短讯 · Brève · 1 分钟</span><h1 class="fr-t">Paris : les patinoires d’hiver ouvrent leurs portes</h1><div class="zh-t" style="font-size:19px;margin:6px 0 18px">巴黎冬季溜冰场陆续开放</div>
{pairs(brev_text)}<p class="cap2">2026 年 12 月 17 日 · 据法国媒体报道编写（示例）</p>
{fold(3)}
<div class="nav2"><div class="nv"><small>‹ 上一条短讯</small><b>Vacances de Noël : les gares s’attendent à une forte affluence</b></div><div class="nv r"><small>下一条短讯 ›</small><b>La galette des rois arrive déjà en boulangerie</b></div></div>
</div></div>{FOOT}''', KIT + '''
.paper{position:relative;max-width:820px;margin:0 auto;background:var(--paper);border-radius:24px;padding:32px 64px 36px}
.paper h1{font-size:36px;font-weight:400;line-height:1.22;margin-top:8px}''')

# ====================================================================== 6 · 生活小事列表
hs = [('La bise : combien, et où ?', '贴面礼：亲几下？各地不一样', '巴黎两下，南方三下，有的地方四下……'),
      ('On ne dit pas « bon appétit » partout', '“祝你胃口好”不是哪里都能说', '在正式饭局上，这句话有时反而显得不讲究。'),
      ('Le dimanche, presque tout est fermé', '周日，几乎所有店都关门', '除了面包店和菜市场，周日是休息日。'),
      ('Pourquoi le café est moins cher au comptoir', '为什么在吧台喝咖啡更便宜', '同一杯咖啡，站着喝和坐着喝价格不一样。'),
      ('Le pain se pose sur la table', '面包放在桌上，不放在盘子里', '法国餐桌上，面包直接放在桌布上。'),
      ('Tu ou vous ?', '该说 tu 还是 vous？', '第一次见面用 vous，等对方先说 tu 也不迟。'),
      ('On dit bonjour en entrant', '进店先说 Bonjour', '不打招呼直接点单，会被觉得没礼貌。'),
      ('Les repas durent longtemps', '一顿饭可以吃很久', '午饭两小时也很正常，别急着买单。'),
      ('La file d’attente à la boulangerie', '面包店门口的队伍', '排队的人越多，面包往往越好吃。')]
hc = ''.join(f'<div class="hc"><span class="q fr">«</span><b class="fr-t">{f}</b><span class="zh-t">{z}</span><p class="sub">{d}</p><span class="cap2" style="margin-top:auto">1 分钟读完</span>{hb()}</div>' for f, z, d in hs)
histoires = page('法国新闻 · 生活小事', band('Actualités › Petites histoires', 'Petites histoires.', '在法国生活的小事和小习惯，一分钟读完。', 3, '<small>共 31 篇</small>', 46) + f'''
<div class="wall"><div style="display:flex;justify-content:flex-end;margin-bottom:14px">{SAMPLE}</div><div class="hcs">{hc}</div>
<div class="pg"><a class="on">1</a><a>2{hb()}</a><a>3{hb()}</a><a>4{hb()}</a><a>›{hb()}</a></div></div>{FOOT}''', KIT + '''
.hcs{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.hc{position:relative;display:flex;flex-direction:column;gap:6px;min-height:200px;padding:20px 24px;border-radius:20px;background:var(--paper)}
.hc .q{font-size:40px;line-height:.6;color:var(--orange);height:20px}.hc b{font-weight:400;font-size:21px;line-height:1.3}.hc .zh-t{font-size:15px}.hc .sub{line-height:1.7}''')

# ====================================================================== 7 · 生活小事详情
ht = [('En France, on se fait la bise pour dire bonjour à des amis, à la famille, parfois à des collègues.', '在法国，和朋友、家人，有时和同事打招呼时会贴面。'),
      ('Mais combien de bises ? Cela dépend <span class="x">de la région</span> : deux à Paris, souvent trois dans le Sud, parfois quatre ailleurs.', '亲几下呢？看地方：巴黎两下，南方常常三下，有些地方四下。'),
      ('<span class="x">Dans le doute</span>, on laisse l’autre commencer… et on suit le mouvement.', '拿不准的时候，就让对方先来，跟着节奏走。')]
counts = [('Paris', '2'), ('Lyon', '2 ou 3'), ('Montpellier', '3'), ('Nantes', '2 ou 4')]
histoire = page('法国新闻 · 生活小事', band('Actualités › Petites histoires', '', '', 0, '', 0, tabs=False).replace('<h1 style="font-size:0px"></h1><div class="zh"></div>', '') + f'''
<div class="wall"><div class="paper">{hb()}
<div class="bar2"><span class="mode"><a>法文</a><a class="on">中法对照</a>{hb()}</span><span class="tl">{ic('play',12)} 听朗读</span><span class="tl">{ic('bookmark',13)} 收藏</span><span style="margin-left:auto">{SAMPLE}</span></div>
<span class="fmt">生活小事 · Petite histoire · 1 分钟</span><h1 class="fr-t">La bise : combien, et où ?</h1><div class="zh-t" style="font-size:19px;margin:6px 0 18px">贴面礼：亲几下？各地不一样</div>
{pairs(ht)}
<div class="cnt">{''.join(f'<div><span class="fr-t">{c}</span><b class="fr num">{n}</b></div>' for c,n in counts)}</div><p class="cap2" style="text-align:center;margin-top:6px">常见说法，各家习惯也不同，仅供参考</p>
{fold(2)}
<div class="sh" style="margin-top:22px"><span class="lab" style="--lc:var(--red)">Encore une · 再读一篇</span></div>
<div class="nav2"><div class="nv"><b>On dit bonjour en entrant</b><small>进店先说 Bonjour</small></div><div class="nv"><b>Tu ou vous ?</b><small>该说 tu 还是 vous？</small></div><div class="nv"><b>Le pain se pose sur la table</b><small>面包放在桌上</small></div></div>
</div></div>{FOOT}''', KIT + '''
.paper{position:relative;max-width:820px;margin:0 auto;background:var(--paper);border-radius:24px;padding:32px 64px 36px}
.paper h1{font-size:38px;font-weight:400;line-height:1.2;margin-top:8px}
.cnt{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:6px}
.cnt div{text-align:center;padding:14px 8px;border-radius:16px;background:var(--cream)}.cnt .fr-t{display:block;font-size:15px}.cnt b{display:block;font-size:26px;margin-top:2px}''')

# ====================================================================== 8 · 音频列表
series = [('Une rue, une histoire', '一条街，一段故事', 6), ('Les sons de Paris', '巴黎之声', 5), ('Conversations au café', '咖啡馆里的闲聊', 7)]
eps = [('Une rue, une histoire', 'La rue Mouffetard', '穆浮塔街', '8:40'), ('Les sons de Paris', 'Ce que disent les cloches de Notre-Dame', '圣母院的钟声', '6:10'),
       ('Conversations au café', 'Parler du temps qu’il fait', '聊天气', '5:20'), ('Les sons de Paris', 'Le marché d’Aligre, un samedi matin', '阿里格尔集市的周六早晨', '5:05'),
       ('Une rue, une histoire', 'La rue des Martyrs', '殉道者街', '7:55'), ('Conversations au café', 'Commander comme un habitué', '像熟客一样点单', '4:40')]
el = ''.join(f'<div class="ep"><span class="pb">{ic("play",13)}</span><div><span class="cap2">{s}</span><b class="fr-t">{t}</b><span class="zh-t">{z}</span></div><div class="mw">{"".join(f"<i style=height:{h}px></i>" for h in [6,10,14,8,16,12,18,9,6,13,17,8,12,6])}</div><span class="cap2">带文稿 · 中法字幕</span><span class="num fr">{d}</span></div>' for s, t, z, d in eps)
ecouter = page('法国新闻 · 音频', band('Actualités › À écouter', 'À écouter.', '法国的声音：街道、集市、咖啡馆里的对话。每段都有中法对照文稿。', 4, '<small>共 18 段</small>', 46) + f'''
<div class="wall"><div class="ga2">
<section><div class="card feat">{hb()}{frame(AR + ' 60% 70%/cover', 220, ';width:300px;flex-shrink:0')}<div style="flex:1"><span class="fmt">Une rue, une histoire · 一条街，一段故事</span><h2 class="fr-t">La rue Mouffetard</h2><div class="zh-t" style="font-size:17px">穆浮塔街：巴黎最老的集市街之一</div>
<div class="pl"><span class="big">{ic('play',18)}</span><div class="w">{''.join(f'<i style="height:{h}px"></i>' for h in [8,14,20,10,24,16,28,14,9,20,26,12,18,8,22,28,16,10,24,14,8,20,26,10,16,22,9,15,21,12])}</div><span class="num fr">8:40</span></div><span class="cap2">带中法对照文稿 · 可调语速</span></div></div>
<div class="card" style="margin-top:20px">{hb()}<div style="display:flex;justify-content:space-between;align-items:center"><span class="lab" style="--lc:var(--plum)">Tous les épisodes · 全部音频</span>{SAMPLE}</div>{el}</div></section>
<aside class="card">{hb()}<span class="lab" style="--lc:var(--plum)">Les séries · 系列</span>{''.join(f'<div class="se"><b class="fr-t">{a}</b><span class="zh-t">{b}</span><span class="cap2">{n} 集</span></div>' for a,b,n in series)}<p class="sub" style="margin-top:12px;line-height:1.7">可以边做别的事边听，也可以打开文稿逐句看。</p></aside></div></div>{FOOT}''', KIT + '''
.ga2{display:grid;grid-template-columns:1fr 360px;gap:22px;align-items:start}
.feat{display:flex;gap:28px;padding:20px;align-items:center}.feat h2{font-size:32px;font-weight:400;margin:8px 0 4px}
.pl{display:flex;align-items:center;gap:14px;margin:18px 0 8px}.pl .big{width:52px;height:52px;border-radius:50%;background:var(--navy);color:var(--cream);display:grid;place-items:center}
.pl .w{display:flex;align-items:center;gap:3px;flex:1}.pl .w i{width:3px;border-radius:2px;background:#c9c3b8}.pl .w i:nth-child(-n+9){background:var(--plum)}.pl .num{font-size:18px}
.ep{display:grid;grid-template-columns:40px 1fr 120px 110px 50px;gap:14px;align-items:center;padding:13px 0;border-bottom:1px dashed var(--rule)}.ep:last-child{border:0}
.ep .pb{width:36px;height:36px;border-radius:50%;background:var(--navy);color:var(--cream);display:grid;place-items:center}
.ep b{display:block;font-weight:400;font-size:16.5px}.ep .zh-t{font-size:13px}.ep .num{font-size:16px;text-align:right}
.mw{display:flex;align-items:center;gap:3px}.mw i{width:3px;border-radius:2px;background:#d7d0c5}
.se{padding:12px 0;border-bottom:1px dashed var(--rule)}.se b{display:block;font-weight:400;font-size:16px}.se .zh-t{font-size:13px;margin-right:8px}''')

# ====================================================================== 9 · 音频播放页
tr = [('00:00', 'Bienvenue rue Mouffetard, l’une des plus anciennes rues de Paris.', '欢迎来到穆浮塔街，巴黎最古老的街道之一。', 'd'),
      ('00:07', 'Le matin, les commerçants installent leurs étals : fruits, fromages, poissons.', '早上，商贩们摆出摊位：水果、奶酪、鱼。', 'cur'),
      ('00:14', 'On entend les voix qui <span class="x">interpellent</span> les passants.', '你能听到吆喝路人的声音。', ''),
      ('00:20', 'Au bout de la rue, une petite place et sa fontaine.', '街的尽头是一个小广场和一座喷泉。', ''),
      ('00:26', 'C’est ici qu’Hemingway a habité, dit-on, dans les années vingt.', '据说海明威二十年代曾住在这里。', '')]
trh = ''.join(f'<div class="ln {c}"><span class="num fr">{t}</span><div><p class="fr-t">{f}</p><p class="zh-t">{z}</p></div></div>' for t, f, z, c in tr)
audio = page('法国新闻 · 音频播放', band('Actualités › À écouter › Une rue, une histoire', '', '', 0, '', 0, tabs=False).replace('<h1 style="font-size:0px"></h1><div class="zh"></div>', '') + f'''
<div class="wall"><div class="gp2">
<section class="card main">{hb()}
<div class="hd">{frame(AR + ' 60% 70%/cover', 170, ';width:240px;flex-shrink:0')}<div><span class="fmt">Une rue, une histoire · 第 4 集</span><h1 class="fr-t">La rue Mouffetard</h1><div class="zh-t" style="font-size:17px">穆浮塔街：巴黎最老的集市街之一</div>
<div class="pl"><span>{ic('back15',18)}</span><span class="big">{ic('pause',18)}</span><span>{ic('fwd15',18)}</span><div class="w">{''.join(f'<i style="height:{h}px"></i>' for h in [8,14,20,10,24,16,28,14,9,20,26,12,18,8,22,28,16,10,24,14,8,20,26,10,16,22,9,15,21,12,24,10])}</div><span class="num fr" style="font-size:16px">00:09 / 08:40</span></div>
<div style="display:flex;gap:8px"><span class="pill ghost">1.0×{hb('#cfc6bb')}</span><span class="pill ghost">{ic('bookmark',11)} 收藏{hb('#cfc6bb')}</span>{SAMPLE}</div></div></div>
<div class="bar2" style="margin-top:22px"><span class="lab" style="--lc:var(--plum)">Transcription · 文稿</span><span class="mode" style="margin-left:auto"><a>只看法文</a><a class="on">中法对照</a><a>隐藏文稿</a>{hb()}</span><span class="tl">{ic('repeat',13)} 跟随朗读滚动</span></div>
{trh}
{fold(3)}</section>
<aside class="card">{hb()}<span class="lab" style="--lc:var(--plum)">Dans la série · 同一系列</span>
{''.join(f'<div class="se{" on" if n=="4" else ""}"><span class="num fr">{n}</span><div><b class="fr-t">{a}</b><span class="zh-t">{b}</span></div><span class="cap2">{d}</span>{hb("var(--orange)") if n=="4" else ""}</div>' for n,a,b,d in [('1','La rue des Martyrs','殉道者街','7:55'),('2','La rue Saint-Rustique','圣吕斯蒂克街','6:30'),('3','La rue Crémieux','克雷米厄街','5:45'),('4','La rue Mouffetard','穆浮塔街','8:40'),('5','Le passage des Panoramas','全景廊街','7:10'),('6','La rue de Lappe','拉普街','6:05')])}</aside></div></div>{FOOT}''', KIT + '''
.gp2{display:grid;grid-template-columns:1fr 360px;gap:22px;align-items:start}
.main{padding:26px 34px}
.hd{display:flex;gap:28px;align-items:center}.hd h1{font-size:36px;font-weight:400;margin:6px 0 2px}
.pl{display:flex;align-items:center;gap:14px;margin:14px 0 10px;color:var(--plum)}.pl .big{width:50px;height:50px;border-radius:50%;background:var(--navy);color:var(--cream);display:grid;place-items:center}
.pl .w{display:flex;align-items:center;gap:3px;flex:1}.pl .w i{width:3px;border-radius:2px;background:#c9c3b8}.pl .w i:nth-child(-n+5){background:var(--plum)}
.ln{display:flex;gap:18px;padding:12px 14px;border-radius:14px}.ln .num{font-size:15px;width:48px;padding-top:3px;color:var(--faint)}
.ln .fr-t{font-size:18px;line-height:1.6;color:#9a9caa}.ln .zh-t{font-size:14px;color:#b5b2bb}
.ln.d .fr-t{color:var(--ink2)}.ln.d .zh-t{color:#8a8794}.ln.cur{background:#f6f0f6}.ln.cur .fr-t{color:var(--navy)}.ln.cur .zh-t{color:#8a8794}.ln.cur .num{color:var(--plum)}
.se{position:relative;display:flex;align-items:center;gap:12px;padding:11px 10px;border-radius:12px;border-bottom:1px dashed var(--rule)}.se>div{flex:1}
.se b{display:block;font-weight:400;font-size:15.5px}.se .zh-t{font-size:13px}.se .num{font-size:16px}.se.on{background:#fdf1e6;border:0}''')

PAGES = {'a1-news-home': home, 'a2-news-recits': recits_list, 'a3-news-article': article, 'a4-news-breves': breves_list, 'a5-news-breve': breve,
         'a6-news-histoires': histoires, 'a7-news-histoire': histoire, 'a8-news-ecouter': ecouter, 'a9-news-audio': audio}

# ====================================================================== 3b · 长文文章页（加宽：左原文，右「顺便学点法语」）
import news2 as _n2
_mr = ''.join(f'<div class="mo"><span class="fmt">{t}</span><b class="fr-t">{f}</b><span class="zh-t">{z}</span></div>' for t, f, z in
              [('长文', 'Pourquoi les Français aiment tant les marchés', '法国人为什么这么爱逛集市'), ('生活小事', 'La bise : combien, et où ?', '贴面礼：亲几下？'), ('短讯', 'La galette des rois arrive déjà en boulangerie', '国王饼已经悄悄上架')])
_el = ''.join(f'<div class="e"><b class="fr-t">{a}</b><span class="zh-t">{b}</span><span class="pl2">{ic("volume",12)}</span></div>' for a, b in _n2.exps)
article_wide = page('法国新闻 · 文章', band('Actualités › Récits', '', '', 0, '', 0, tabs=False).replace('<h1 style="font-size:0px"></h1><div class="zh"></div>', '') + f'''
<div class="wall"><div class="gw">
<article class="card ar">{hb()}
<div class="bar2"><span class="mode"><a>法文</a><a class="on">中法对照</a>{hb()}</span><span class="tl">{ic('play',12)} 听朗读</span><span class="tl">{ic('type',13)} 字号</span><span class="tl">{ic('bookmark',13)} 收藏</span><span style="margin-left:auto">{SAMPLE}</span></div>
<span class="fmt">长文 · Récit · 4 分钟</span>
<h1 class="fr-t">À Strasbourg, le marché de Noël ouvre ses chalets</h1><div class="zh-t" style="font-size:20px;margin:6px 0 20px">斯特拉斯堡圣诞集市开张</div>
{frame(PA + ' 40% 60%/cover', 360)}<div class="cap2" style="margin:8px 4px 0">图：塞纳河畔的冬日早晨（示意图片）</div>
<div class="body">{_n2.pp}</div>
<div class="pop">{hb(None,'thick')}<b class="fr">fait à la main</b><div class="zh-t" style="color:var(--navy)">手工制作的</div><span class="cap2">{ic('volume',12)} 发音 · ＋ 生词本</span></div>
<p class="cap2" style="margin-top:4px">2026 年 12 月 · 编辑整理（示例）</p>
<div class="nx"><span class="lab" style="--lc:var(--navy)">À lire ensuite · 接着读</span><div class="mos">{_mr}</div></div>
</article>
<aside class="card lrn">{hb()}
<div class="lh"><div><span class="fr" style="color:var(--green);font-size:19px">Pour aller plus loin</span><div class="zh-t" style="color:var(--navy);font-size:15px">顺便学点法语</div></div><span class="cap2">收起 ›</span></div>
<p class="cap2" style="margin:2px 0 4px;line-height:1.7">不想学也没关系，收起后这一栏会变成右边一个小书签。</p>
<div class="blk"><h5 class="zh-t">本文表达 · 6</h5>{_el}<a class="cap2" style="display:inline-block;margin-top:8px">＋ 全部加入生词本</a></div>
<div class="blk"><h5 class="zh-t">小知识</h5><p class="zh-t" style="font-size:14px;line-height:1.85;color:var(--navy)"><b class="fr-t">bredele</b> 是阿尔萨斯方言里的圣诞小饼干，很多家庭每年 12 月要烤好几种，装在铁盒里送给邻居。</p></div>
<div class="blk"><h5 class="zh-t">读后一问</h5><p class="fr-t" style="font-size:15px;margin-bottom:8px">Quand faut-il venir pour éviter la foule ?</p>
<div class="op">A. Le samedi soir</div><div class="op on">B. Tôt le matin, en semaine {ic('check',12)}</div><div class="op">C. La veille de Noël</div></div>
</aside></div></div>{FOOT}''', KIT + '''
.gw{display:grid;grid-template-columns:1fr 380px;gap:24px;align-items:start}
.ar{position:relative;padding:32px 56px 36px}
.ar h1{font-size:42px;font-weight:400;line-height:1.18;margin-top:8px}
.body{margin-top:24px}.body .pa .f{font-size:20px}
.pop{position:absolute;left:150px;top:884px;width:250px;background:var(--paper);border-radius:14px;padding:12px 16px;box-shadow:0 12px 26px #28264414;z-index:3}
.pop b{display:block;font-size:22px;color:var(--navy)}
.nx{margin-top:26px;padding-top:20px;border-top:1px solid var(--rule)}.mos{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:10px}
.mo{display:flex;flex-direction:column;gap:2px;padding:14px 16px;border-radius:16px;background:var(--cream)}.mo b{font-weight:400;font-size:16px;line-height:1.35}.mo .zh-t{font-size:13px}
.lrn{padding:24px 26px;position:sticky;top:20px}
.lh{display:flex;justify-content:space-between;align-items:flex-start}
.blk{padding:16px 0;border-top:1px dashed var(--rule);margin-top:10px}
.blk h5{font-size:13px;font-weight:400;color:var(--soft);margin-bottom:6px}
.e{display:grid;grid-template-columns:1fr auto 18px;gap:8px;align-items:baseline;padding:6px 0;border-bottom:1px dotted var(--rule)}.e b{font-weight:400;font-size:15px}.e span{font-size:13px}.e .pl2{color:var(--faint)}
.op{font-family:var(--serif);font-size:14px;padding:7px 10px;border-radius:10px;color:var(--ink2);display:flex;gap:6px;align-items:center}.op.on{background:#eef4ef;color:var(--green)}''')
PAGES['a3-news-article'] = article_wide

# ====================================================================== 1b · 板块首页（改进版）
def band2():
    items = ''.join(f'<a class="{"on" if i == 0 else ""}">{z}{f" <i>{f}</i>" if f else ""}{"" if i == 0 else hb()}</a>' for i, (z, f, n) in enumerate(TABS))
    return f'''<div class="band">{nav()}<div class="head"><div><span class="k">Actualités · 法国新闻</span><h1 style="font-size:50px">La France, en douceur.</h1><div class="zh">慢慢读懂法国：新闻、生活小事和一点法国人的日常。</div></div>
<div class="r"><a class="qk2">{ic("bookmark",13)} 我的收藏 <b class="fr">12</b></a></div></div><div class="ftabs">{items}</div></div>'''

brv2 = [('Paris : les patinoires d’hiver ouvrent leurs portes', '巴黎冬季溜冰场陆续开放', '17 déc.'), ('La galette des rois arrive déjà en boulangerie', '国王饼已经悄悄上架', '17 déc.'),
        ('Vacances de Noël : les gares s’attendent à une forte affluence', '圣诞假期，火车站预计客流高峰', '16 déc.'), ('Météo : un froid sec attendu ce week-end', '周末将迎来干冷天气', '15 déc.'),
        ('Lyon : les illuminations attirent les promeneurs', '里昂灯光吸引了散步的人们', '12 déc.')]
bl2 = ''.join(f'<div class="b2"><span class="fr d">{d}</span><div><b class="fr-t">{f}</b><span class="zh-t">{z}</span></div></div>' for f, z, d in brv2)
st2 = ''.join(f'<div class="h2c"><b class="fr-t">{f}</b><span class="zh-t">{z}</span><span class="cap2">1 分钟</span></div>' for f, z in stories)
rc2 = [('Une journée dans un café de quartier', '街角咖啡馆的一天', '9 分钟', f'{AR} 5% 98%/240%', '从早上七点第一杯浓缩，到深夜最后一杯红酒。'),
       ('Montmartre, loin des touristes', '远离游客的蒙马特', '8 分钟', f'{PA} 85% 25%/230%', '绕过人群，山坡另一边是葡萄园和安静的小巷。'),
       ('Les jardins partagés de Paris', '巴黎的共享菜园', '7 分钟', f'{PA} 10% 85%/260%', '楼顶、铁路边、学校后院，巴黎人在城市缝隙里种菜。')]
rcc = ''.join(f'<div class="r2">{frame(img, 170)}<span class="fmt">长文 · {m}</span><h4 class="fr-t">{f}</h4><span class="zh-t">{z}</span><p class="sub">{d}</p></div>' for f, z, m, img, d in rc2)
au2 = ''.join(f'<div class="a2"><span class="pb">{ic("play",13)}</span><div><b class="fr-t">{a}</b><small class="zh-t">{b}</small></div><span class="cap2">{c}</span></div>' for a, b, c in [('Une rue, une histoire : la rue Mouffetard', '一条街，一段故事', '8 分钟'), ('Ce que disent les cloches de Notre-Dame', '圣母院的钟声', '6 分钟'), ('Le marché d’Aligre, un samedi matin', '阿里格尔集市的周六早晨', '5 分钟')])
home2 = page('法国新闻 · 首页（改进版）', band2() + f'''
<div class="wall">
<div class="r1"><article class="card lead2">{hb('var(--navy)','thick')}{frame(PA + ' 40% 55%/cover', 420)}
<div class="lt"><div style="display:flex;justify-content:space-between;align-items:center"><span class="fmt">长文 · Récit · 4 分钟</span>{SAMPLE}</div>
<h2 class="fr-t">À Strasbourg, le marché de Noël ouvre ses chalets</h2><div class="zh-t" style="font-size:19px">斯特拉斯堡圣诞集市开张</div>
<p class="fr-t chap">Plus de trois cents chalets s’installent au pied de la cathédrale, entre vin chaud et bredele. Le soir, la place sent la cannelle.</p>
<p class="zh-t cz">三百多个木屋摊位在大教堂脚下摆开，傍晚的广场满是肉桂的香味。</p>
<div class="ft"><a class="chipb on">开始阅读 {ic('arrow',12)}</a><a class="chipb">{ic('play',11)} 先听一遍{hb()}</a><span class="cap2" style="margin-left:auto">可切换中法对照</span></div></div></article>
<aside class="side2"><div class="sh"><span class="lab" style="--lc:var(--blue)">Brèves · 短讯</span><span class="sub">一两分钟读完</span></div>{bl2}<a class="cap2 more">全部短讯 ›</a></aside></div>
<section class="sec"><div class="sh"><span class="lab" style="--lc:var(--red)">Petites histoires · 生活小事</span><span class="sub">在法国生活的小事和小习惯</span><a class="cap2" style="margin-left:auto">全部 ›</a></div><div class="h2s">{st2}</div></section>
<section class="sec r3"><div><div class="sh"><span class="lab" style="--lc:var(--orange)">Récits · 长文</span><span class="sub">慢慢读的故事和报道</span><a class="cap2" style="margin-left:auto">全部长文 ›</a></div><div class="r2s">{rcc}</div></div>
<div><div class="sh"><span class="lab" style="--lc:var(--plum)">À écouter · 听一听</span><span class="sub">带中法对照文稿</span><a class="cap2" style="margin-left:auto">全部 ›</a></div><div class="aus2">{au2}</div></div></section>
</div>{FOOT}''', KIT + '''
.ftabs a i{color:inherit;opacity:.7}
.qk2{display:inline-flex;align-items:center;gap:6px;font-family:var(--zh);font-size:14px;color:var(--navy)}.qk2 b{color:var(--orange);font-size:16px}
.r1{display:grid;grid-template-columns:1fr 400px;gap:24px;align-items:stretch}
.lead2{display:grid;grid-template-columns:1.15fr 1fr;gap:32px;padding:22px}
.lt{display:flex;flex-direction:column;padding:8px 8px 4px 0}.lt h2{font-size:36px;font-weight:400;line-height:1.2;margin:14px 0 6px}
.chap{font-size:17.5px;line-height:1.75;margin-top:18px;color:var(--ink2)}.cz{font-size:14.5px;line-height:1.8;color:#8a8794;margin-top:6px}
.lt .ft{margin-top:auto;display:flex;gap:10px;align-items:center}
.side2{background:#fffdf8e6;border-radius:22px;padding:22px 24px;border:1.5px solid #d9d1c5;display:flex;flex-direction:column}
.b2{display:flex;gap:14px;padding:12px 0;border-bottom:1px dashed var(--rule)}.b2:last-of-type{border:0}
.b2 .d{font-size:13px;color:var(--orange);width:52px;flex-shrink:0;padding-top:3px}.b2 b{display:block;font-weight:400;font-size:16px;line-height:1.35}.b2 .zh-t{font-size:13px}
.side2 .more{margin-top:auto}
.sec{margin-top:32px}.sh{display:flex;align-items:baseline;gap:12px;margin-bottom:12px}
.h2s{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.h2c{display:flex;flex-direction:column;gap:4px;padding:16px 20px;border-radius:18px;background:#fffdf8e6;border:1.5px solid #d9d1c5;border-top:4px solid var(--red)}
.h2c b{font-weight:400;font-size:17px;line-height:1.35}.h2c .zh-t{font-size:13.5px}.h2c .cap2{margin-top:6px}
.r3{display:grid;grid-template-columns:1fr 400px;gap:24px;align-items:start}
.r2s{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.r2{display:flex;flex-direction:column;gap:3px;background:#fffdf8e6;border-radius:20px;padding:12px 12px 16px;border:1.5px solid #d9d1c5}
.r2 .fmt{margin:10px 4px 0}.r2 h4{font-weight:400;font-size:17.5px;line-height:1.3;margin:0 4px}.r2 .zh-t{margin:0 4px;font-size:13.5px}.r2 .sub{margin:6px 4px 0;line-height:1.7}
.aus2{background:#fffdf8e6;border-radius:20px;padding:8px 20px;border:1.5px solid #d9d1c5}
.a2{display:flex;align-items:center;gap:12px;padding:14px 0;border-bottom:1px dashed var(--rule)}.a2:last-child{border:0}
.a2 .pb{width:38px;height:38px;border-radius:50%;background:var(--navy);color:var(--cream);display:grid;place-items:center;flex-shrink:0}
.a2 b{display:block;font-weight:400;font-size:15px}.a2 small{font-size:12.5px}.a2 .cap2{margin-left:auto;white-space:nowrap}''')
PAGES['a1b-news-home-v2'] = home2

# ====================================================================== 1c · 改进版的三种线条与配色
_V = {
 'a1c-news-home-quiet': '''<style>
.wall{background:#fbf8f2!important}
.lead2>.hb{display:none}.lead2{border:1px solid #e3dccf}
.frm>.hb.thick{border-width:1.5px!important;filter:none!important}
.side2,.h2c,.r2,.aus2{background:#fff!important;border:1px solid #e9e2d6!important}
.h2c{border-top:1px solid #e9e2d6!important}
.chipb .hb{filter:none!important;border-width:1px!important}
</style>''',
 'a1c-news-home-soft': '''<style>
.wall{background:linear-gradient(#e3eee8 1px,transparent 1px) 0 0/68px 52px,linear-gradient(90deg,#e3eee8 1px,transparent 1px) 0 0/68px 52px,#eaf3ee!important}
.lead2{box-shadow:0 14px 34px #2f4a3d14}
.side2,.h2c,.r2,.aus2{background:#fffdf8!important;border:0!important;box-shadow:0 6px 20px #2f4a3d12}
.h2c{border-top:0!important}
</style>''',
 'a1c-news-home-affiche': '''<style>
.wall{background:#fbf6ee!important}
.lead2{background:#fffdf8}
.side2{background:#d9e6f1!important;border:0!important}
.h2c{background:#f6dcd6!important;border:0!important}
.r2{background:#f6e7b9!important;border:0!important}
.aus2{background:#e9def0!important;border:0!important}
.b2,.a2{border-color:#00000018!important}
</style>''',
}
for _k, _css in _V.items():
    PAGES[_k] = home2.replace('</body>', _css + '</body>')

# ====================================================================== 1d · 定稿候选：柔和版 + 淡格纹 + 右侧搜索与收藏
_rt = f'<div class="rt"><span class="sb2">{ic("search",13)}搜索文章、地名、词语{hb()}</span><span class="qk">{ic("bookmark",13)} 收藏 <b class="fr num">12</b>{hb()}</span></div>'
_h = home2.replace('<div class="r"><a class="qk2">' + ic("bookmark", 13) + ' 我的收藏 <b class="fr">12</b></a></div>', '<div class="r"></div>', 1)
assert _h != home2
_h = _h.replace('</a></div></div>\n<div class="wall">', '</a>' + _rt + '</div></div>\n<div class="wall">', 1)
assert 'class="rt"' in _h
PAGES['a1d-news-home-final'] = _h.replace('</body>', _V['a1c-news-home-soft'].replace('#e3eee8 1px', '#d3e6dc 1.2px').replace('#e3eee8 1px', '#d3e6dc 1.2px') + '</body>')
