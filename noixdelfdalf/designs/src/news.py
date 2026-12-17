"""法国新闻板块（原「阅读精听」）：按日期出刊、按篇幅组织，不按水平、不按主题分类。
风格沿用用户现有内页：蜜桃色抬头 + 薄荷瓷砖底 + 奶油卡片手绘描边，Journal / Georgia / 霞鹜文楷。"""
from common import ic
from fcommon import WOB, hb

NAVS = [('首页', 'Accueil', 0), ('系统学习', 'Apprendre', 0), ('法国新闻', 'Actualités', 1), ('题库练习', 'S’exercer', 0), ('找老师', 'Professeurs', 0)]


def nav():
    links = ''.join(f'<a class="{"on" if o else ""}">{z}<i>{f}</i></a>' for z, f, o in NAVS)
    return f'''<header class="nav"><a class="brand"><img src="../assets/hutao-logo.png" alt=""><span><b>胡桃法语</b><small>Maison Noix</small></span></a>
<nav class="links">{links}</nav><span class="search">{ic('search',14)}搜索新闻、词汇、表达{hb()}</span><span class="me">M{hb()}</span></header>'''


CSS = '''
body.tall{height:auto;overflow:visible}
.band{background:var(--peach);padding-bottom:26px}
.band .nav{background:transparent}
.band .head{display:flex;align-items:flex-end;padding:14px 64px 0}
.band .k{font-family:var(--fr);font-weight:700;font-size:20px;color:var(--orange)}
.band h1{font-family:var(--fr);font-weight:700;font-size:54px;line-height:1.1;color:var(--green);transform:rotate(-1.2deg);transform-origin:left bottom;margin:2px 0 4px}
.band .zh{font-family:var(--zh);font-size:19px;color:var(--navy)}
.band .r{margin-left:auto;text-align:right}
.band .r .d{font-family:var(--fr);font-weight:700;font-size:28px;color:var(--orange)}
.band .r small{display:block;font-family:var(--zh);font-size:14px;color:var(--navy);margin-top:2px}
.wall{background:linear-gradient(var(--mint-line) 1.5px,transparent 1.5px) 0 0/68px 52px,linear-gradient(90deg,var(--mint-line) 1.5px,transparent 1.5px) 0 0/68px 52px,var(--mint);padding:26px 64px 40px}
.card{position:relative;border-radius:22px;background:var(--paper);padding:26px 30px}
.lab{font-family:var(--fr);font-weight:700;font-size:18px;color:var(--lc,var(--blue))}
.h2{font-family:var(--zh);font-size:25px;font-weight:700;margin:2px 0 4px}
.sub{font-size:13px;color:var(--soft)}
.frm{position:relative;border-radius:12px;padding:6px}
.frm .img{position:absolute;inset:6px;border-radius:8px;background:var(--img)}
.chipb{display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 14px;border-radius:30px;font-family:var(--zh);font-size:13px;position:relative;white-space:nowrap}
.chipb.on{background:var(--navy);color:var(--cream)}
.mode{display:inline-flex;gap:4px;padding:4px;border-radius:30px;position:relative;background:var(--paper)}
.mode a{font-family:var(--zh);font-size:13px;padding:5px 14px;border-radius:30px;color:var(--soft)}
.mode a.on{background:var(--navy);color:var(--cream)}
.tag{font-family:var(--zh);font-size:11px;color:var(--soft);border:1.5px dashed #d8b9a6;border-radius:20px;padding:2px 9px}
.fr-t{font-family:var(--serif)}
.zh-t{font-family:var(--zh);color:var(--ink2)}
.meta{display:flex;gap:14px;align-items:center;font-size:12px;color:var(--soft)}
.meta span{display:flex;gap:5px;align-items:center}
.ul{border-bottom:2.5px solid var(--orange);padding-bottom:1px}
'''

SAMPLE = '<span class="tag">示例内容</span>'


def page(title, body, style='', tall=True):
    return f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=1440">
<title>{title}</title><link rel="stylesheet" href="final.css"><style>{CSS}{style}</style></head>
<body class="{"tall" if tall else ""}">{WOB}
{body}
</body></html>'''


# ====================================================================== 1 · 今日一期
breves = [
    ('07:45', 'Vacances de Noël : les gares s’attendent à une forte affluence', '圣诞假期：各大火车站预计迎来客流高峰'),
    ('09:10', 'Paris : les patinoires d’hiver ouvrent leurs portes', '巴黎：冬季溜冰场陆续开放'),
    ('11:30', 'Météo : un froid sec attendu en fin de semaine', '天气：本周末将迎来干冷天气'),
    ('14:00', 'Boulangeries : la galette des rois arrive déjà en vitrine', '面包店：国王饼已经提前上架'),
]
br = ''.join(f'''<div class="br"><span class="t fr num">{t}</span><div><div class="fr-t f">{f}</div><div class="zh-t z">{z}</div></div><span class="go">{ic('arrowup',14)}</span></div>''' for t, f, z in breves)
longs = [('Pourquoi les Français aiment tant les marchés', '法国人为什么这么爱逛集市', '12 分钟', 'url(../assets/paris-haze.png) 20% 80%/260%'),
         ('Une journée dans un café de quartier', '街角咖啡馆的一天', '9 分钟', 'url(../assets/arc-haze.png) 10% 95%/260%'),
         ('La bise : combien, et où ?', '贴面礼：亲几下？各地不一样', '7 分钟', 'url(../assets/arc-haze.png) 75% 30%/260%')]
lg = ''.join(f'''<div class="lgc"><div class="frm" style="--img:{img};height:170px"><div class="img"></div>{hb('var(--orange)','thick')}</div>
<h4 class="fr-t">{f}</h4><div class="zh-t" style="font-size:14px">{z}</div><div class="meta" style="margin-top:8px"><span>{ic('clock',12)} {m}</span><span>中法对照</span></div></div>''' for f, z, m, img in longs)
days = [('16', 'mer.', 'Les Français et la sieste'), ('15', 'mar.', 'Le retour des vélos-cargos'), ('14', 'lun.', 'Que mange-t-on à Noël en Provence ?'),
        ('13', 'dim.', 'Le dimanche, les boulangeries ouvrent'), ('12', 'sam.', 'Montmartre sous la neige')]
arch = ''.join(f'<div class="day"><b class="fr num">{d}</b><small class="fr">{w} déc.</small><p class="fr-t">{t}</p>{hb()}</div>' for d, w, t in days)

today = page('法国新闻 · 今日一期', f'''
<div class="band">{nav()}<div class="head"><div><span class="k">Actualités · 法国新闻</span><h1>La France, chaque matin.</h1><div class="zh">每天早上，读懂一点法国。法文原文、中法对照，点词就能查。</div></div>
<div class="r"><div class="d">jeu. 17 déc.</div><small>第 128 期 · 今日 1 篇头条 · 4 条快讯 · 2 段音频</small></div></div></div>
<div class="wall">
<div class="g1">
<article class="card lead">{hb()}
<div style="display:flex;justify-content:space-between;align-items:center"><span class="lab" style="--lc:var(--orange)">À la une · 今日头条</span>{SAMPLE}</div>
<div class="lw"><div class="frm" style="--img:url(../assets/paris-haze.png) 40% 55%/cover;height:372px"><div class="img"></div>{hb('var(--orange)','thick')}</div>
<div class="lt"><h2 class="fr-t">À Strasbourg, le marché de Noël ouvre ses chalets</h2><div class="zh-t" style="font-size:18px;margin-top:4px">斯特拉斯堡圣诞集市开张</div>
<p class="fr-t chap">Plus de trois cents chalets s’installent au pied de la cathédrale, entre <span class="ul">vin chaud</span> et bredele.</p>
<p class="zh-t" style="font-size:14px;line-height:1.8">三百多个木屋摊位在大教堂脚下摆开，热红酒和阿尔萨斯小饼干的香气飘满广场。</p>
<div class="meta" style="margin-top:14px"><span>{ic('clock',12)} 4 分钟</span><span>{ic('headphones',12)} 原声朗读 3:10</span><span>{ic('note',12)} 本文表达 <b class="num">6</b></span></div>
<div style="display:flex;gap:10px;margin-top:16px"><a class="chipb on">读法文原文</a><a class="chipb">中法对照{hb()}</a><a class="chipb">{ic('play',11)} 先听一遍{hb()}</a></div></div></div></article>
<aside class="side">
<div class="card tip">{hb()}<span class="lab" style="--lc:var(--green)">L’expression du jour</span><div class="ex fr">mettre les petits plats dans les grands</div><div class="zh-t">字面是“把小盘子放进大盘子里”，意思是<b>盛情款待、精心准备一桌好菜</b>。</div>
<div class="fr-t eg">« Pour Noël, ma grand-mère met les petits plats dans les grands. »</div><div class="acts"><span>{ic('volume',13)} 听发音</span><span>{ic('plus',13)} 加入生词本</span></div></div>
<div class="card tip">{hb()}<span class="lab" style="--lc:var(--red)">Le savoir-vivre · 生活小贴士</span><div class="zh-t" style="font-size:15px;line-height:1.85;margin-top:6px;color:var(--navy)">在法国的面包店、小店里，进门先说一句 <b class="fr-t">« Bonjour »</b> 再点单。直接说“我要一个……”会显得有点失礼。</div></div>
</aside></div>
<div class="g2">
<section class="card">{hb()}<div style="display:flex;align-items:baseline;gap:12px"><span class="lab">Brèves · 一分钟快讯</span><span class="sub">按发布时间排列 · 每条都附中文</span></div><div class="brs">{br}</div></section>
<section class="card">{hb()}<span class="lab" style="--lc:var(--plum)">À écouter · 今日音频</span>
<div class="au"><span class="pb">{ic('play',14)}</span><div><b class="fr-t">Le journal en cinq minutes</b><small>5 分钟新闻 · 慢速 · 带文稿</small></div><span class="num">05:00</span></div>
<div class="au"><span class="pb">{ic('play',14)}</span><div><b class="fr-t">Une rue, une histoire : la rue Mouffetard</b><small>一条街，一段故事 · 中法字幕</small></div><span class="num">08:40</span></div>
<p class="sub" style="margin-top:12px;line-height:1.7">每段音频都可以逐句暂停、看对照文稿，听不清的词点一下就能查。</p></section></div>
<section class="g3"><div style="display:flex;align-items:baseline;gap:12px;margin-bottom:14px"><span class="lab" style="--lc:var(--orange)">Grand format · 周末长读</span><span class="sub">慢慢读的深度文章，每周六更新</span></div><div class="lgs">{lg}</div></section>
<section class="g4"><div style="display:flex;align-items:baseline;gap:12px;margin-bottom:14px"><span class="lab" style="--lc:var(--navy)">Les éditions précédentes · 往期</span><span class="sub">按日期翻阅，每天一期</span><a class="chipb" style="margin-left:auto">{ic('calendar',13)} 打开日历{hb()}</a></div><div class="days">{arch}</div></section>
</div>''', '''
.g1{display:grid;grid-template-columns:1fr 390px;gap:22px}
.lw{display:grid;grid-template-columns:400px 1fr;gap:28px;margin-top:16px}
.lt h2{font-size:32px;font-weight:400;line-height:1.25}
.chap{font-size:17px;line-height:1.75;margin:16px 0 6px}
.side{display:flex;flex-direction:column;gap:22px}
.tip .ex{font-size:27px;line-height:1.2;color:var(--navy);margin:10px 0 8px}
.tip .eg{font-style:italic;font-size:14.5px;line-height:1.7;margin-top:10px;color:var(--ink2)}
.tip .acts{display:flex;gap:16px;margin-top:12px;font-size:12px;color:var(--soft)}.tip .acts span{display:flex;gap:5px;align-items:center}
.g2{display:grid;grid-template-columns:1fr 390px;gap:22px;margin-top:22px}
.brs{margin-top:10px}
.br{display:flex;align-items:flex-start;gap:20px;padding:14px 0;border-bottom:1px dashed var(--rule)}.br:last-child{border:0}
.br .t{font-size:19px;width:58px;padding-top:2px}.br .f{font-size:17px;line-height:1.4}.br .z{font-size:14px;margin-top:3px}
.br .go{margin-left:auto;color:var(--soft);padding-top:4px}
.au{display:flex;align-items:center;gap:12px;padding:12px 0;border-bottom:1px dashed var(--rule)}
.au .pb{width:38px;height:38px;border-radius:50%;background:var(--navy);color:var(--cream);display:grid;place-items:center;flex-shrink:0}
.au b{display:block;font-weight:400;font-size:15px}.au small{font-size:12px;color:var(--soft)}.au .num{margin-left:auto;font-size:16px}
.g3,.g4{margin-top:26px}
.lgs{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.lgc{background:var(--paper);border-radius:22px;padding:14px 14px 18px;position:relative}
.lgc h4{font-weight:400;font-size:19px;line-height:1.3;margin:12px 4px 4px}.lgc .zh-t,.lgc .meta{margin-left:4px}
.days{display:grid;grid-template-columns:repeat(5,1fr);gap:16px}
.day{position:relative;background:var(--paper);border-radius:18px;padding:14px 16px}
.day b{font-size:30px;line-height:1}.day small{font-size:13px;color:var(--soft);margin-left:6px}.day p{font-size:14.5px;line-height:1.4;margin-top:8px}''')

# ====================================================================== 2 · 文章：中法对照阅读
paras = [
    ('Depuis vendredi, plus de trois cents chalets en bois <span class="ex1">se sont installés</span> autour de la cathédrale de Strasbourg.',
     '自周五起，三百多个木屋摊位在斯特拉斯堡大教堂周围搭了起来。'),
    ('Les visiteurs y trouvent du <span class="ex1">vin chaud</span>, des bredele — ces petits biscuits alsaciens — et des décorations <span class="ex1 sel">faites à la main</span>.',
     '游客可以在这里买到热红酒、bredele（阿尔萨斯的小饼干），还有各种手工装饰。'),
    ('Pour <span class="ex1">éviter la foule</span>, les habitants conseillent de venir tôt le matin, <span class="ex1">en semaine</span>.',
     '想避开人潮，当地人建议工作日一早就来。'),
    ('Le marché, l’un des plus anciens d’Europe, reste ouvert jusqu’à <span class="ex1">la veille de Noël</span>.',
     '这个欧洲历史最悠久的集市之一，会一直开到平安夜。'),
]
pp = ''.join(f'<div class="pa"><p class="fr-t f">{f}</p><p class="zh-t z">{z}</p></div>' for f, z in paras)
exps = [('s’installer', '安顿下来；（摊位）摆开'), ('le vin chaud', '热红酒'), ('fait à la main', '手工制作的'), ('éviter la foule', '避开人群'), ('en semaine', '在工作日'), ('la veille de Noël', '平安夜')]
el = ''.join(f'<div class="e"><b class="fr-t">{a}</b><span class="zh-t">{b}</span></div>' for a, b in exps)
article = page('法国新闻 · 中法对照阅读', f'''
<div class="band" style="padding-bottom:18px">{nav()}<div class="head"><div><span class="k">Actualités › jeu. 17 déc. › À la une</span></div><div class="r"><small>第 128 期 · 今日头条</small></div></div></div>
<div class="wall"><div class="ga">
<article class="card art">{hb()}
<div class="top"><span class="mode"><a>法文原文</a><a class="on">中法对照</a><a>中文</a>{hb()}</span><span class="sub" style="margin-left:14px">{ic('type',13)} 字号</span><span style="margin-left:auto">{SAMPLE}</span></div>
<h1 class="fr-t">À Strasbourg, le marché de Noël ouvre ses chalets</h1><div class="zh-t" style="font-size:20px;margin:4px 0 16px">斯特拉斯堡圣诞集市开张</div>
<div class="frm" style="--img:url(../assets/paris-haze.png) 40% 60%/cover;height:230px"><div class="img"></div>{hb('var(--orange)','thick')}</div>
<div class="pl"><span class="pb">{ic('pause',13)}</span><div class="w">{''.join(f'<i style="height:{h}px;background:{"var(--navy)" if k<20 else "#c9c3b8"}"></i>' for k,h in enumerate([8,14,20,10,24,16,28,14,9,20,26,12,18,8,22,28,16,10,24,14,8,20,26,10,16,22,9,15,21,12,24,10,8,16,22,14,9,19,27,13]))}</div><small class="num" style="color:var(--navy)">01:04 / 03:10</small><span class="sub">朗读时当前句会高亮</span></div>
<div class="body">{pp}</div>
<div class="pop">{hb(None,'thick')}<div class="pph"><b class="fr">fait à la main</b><span>{ic('volume',15)}</span></div><div class="zh-t" style="color:var(--navy)">adj. 手工制作的</div>
<div class="fr-t" style="font-style:italic;font-size:13px;color:var(--ink2);margin-top:6px">« un pull fait à la main » 一件手织毛衣</div><a class="chipb on" style="margin-top:10px;height:28px">{ic('plus',12)} 加入生词本</a></div>
</article>
<aside class="sd">
<div class="card">{hb()}<span class="lab" style="--lc:var(--green)">Les expressions · 本文表达</span><div class="el">{el}</div><a class="chipb" style="margin-top:12px">{ic('plus',12)} 全部加入生词本{hb()}</a></div>
<div class="card">{hb()}<span class="lab" style="--lc:var(--red)">Le saviez-vous ? · 小知识</span><p class="zh-t" style="font-size:14.5px;line-height:1.85;color:var(--navy);margin-top:6px"><b class="fr-t">bredele</b> 是阿尔萨斯方言里的圣诞小饼干。很多家庭每年 12 月要烤好几种口味，装在铁盒里送给邻居。</p></div>
<div class="card">{hb()}<span class="lab" style="--lc:var(--blue)">Une question · 读后一问</span><p class="fr-t" style="font-size:15px;line-height:1.6;margin:8px 0">Quand faut-il venir pour éviter la foule ?</p>
<div class="op">A. Le samedi après-midi</div><div class="op on">B. Tôt le matin, en semaine{hb('var(--green)')}</div><div class="op">C. La veille de Noël</div></div>
</aside></div></div>''', '''
.ga{display:grid;grid-template-columns:1fr 380px;gap:24px}
.art{padding:30px 44px 36px;position:relative}
.top{display:flex;align-items:center;margin-bottom:20px}.top .sub{display:flex;gap:5px;align-items:center}
.art h1{font-size:38px;font-weight:400;line-height:1.2}
.pl{display:flex;align-items:center;gap:14px;margin:16px 0 8px}
.pl .pb{width:36px;height:36px;border-radius:50%;background:var(--navy);color:var(--cream);display:grid;place-items:center;flex-shrink:0}
.pl .w{display:flex;align-items:center;gap:3px;flex:1;max-width:420px}.pl .w i{width:3px;border-radius:2px}
.body{margin-top:14px}
.pa{padding:14px 0;border-bottom:1px dashed var(--rule)}.pa:last-child{border:0}
.pa .f{font-size:20px;line-height:1.75}.pa .z{font-size:15px;line-height:1.8;margin-top:4px}
.pa:first-child .f{background:#fbf2e4;box-shadow:0 0 0 6px #fbf2e4;border-radius:4px}
.ex1{border-bottom:2.5px solid var(--orange)}.ex1.sel{background:#fde3cf}
.pop{position:absolute;left:150px;top:688px;box-shadow:0 14px 30px #28264412;width:300px;background:var(--paper);border-radius:16px;padding:16px 18px;z-index:3}
.pop .pph{display:flex;align-items:center;justify-content:space-between}.pop .pph b{font-size:24px;color:var(--navy);white-space:nowrap}
.sd{display:flex;flex-direction:column;gap:20px}
.el{margin-top:8px}.e{display:flex;justify-content:space-between;align-items:baseline;padding:9px 0;border-bottom:1px dashed var(--rule)}.e b{font-weight:400;font-size:15.5px}.e span{font-size:13.5px}
.op{font-family:var(--serif);font-size:14px;padding:9px 12px;border-radius:12px;background:var(--cream);margin-top:6px;position:relative}.op.on{background:#e7f1ea}''')

# ====================================================================== 3 · 往期日历
heads = {1: 'Le calendrier de l’Avent', 2: 'Les huîtres de Noël', 3: 'Lyon prépare la fête des Lumières', 4: 'Le vin chaud, une recette', 5: 'Premiers flocons en montagne',
         6: 'La Saint-Nicolas dans l’Est', 7: 'Le sapin : naturel ou artificiel ?', 8: 'La fête des Lumières commence', 9: 'Le froid et les sans-abri', 10: 'Les vitrines des grands magasins',
         11: 'La bûche de Noël', 12: 'Montmartre sous la neige', 13: 'Le dimanche, les boulangeries ouvrent', 14: 'Que mange-t-on à Noël en Provence ?', 15: 'Le retour des vélos-cargos',
         16: 'Les Français et la sieste', 17: 'Le marché de Noël de Strasbourg'}
read_days = {2, 3, 4, 6, 8, 9, 10, 11, 13, 14, 15, 16, 17}
cells = '<div class="wd">' + ''.join(f'<span class="fr">{d}</span>' for d in ['lun.', 'mar.', 'mer.', 'jeu.', 'ven.', 'sam.', 'dim.']) + '</div><div class="cal">'
cells += '<div class="c empty"></div>'  # 2026-12-01 is a Tuesday
for d in range(1, 32):
    if d in heads:
        cls = 'c' + (' today' if d == 17 else '') + (' read' if d in read_days else '')
        dot = f'<i class="ok">{ic("check",11)}</i>' if d in read_days else ''
        cells += f'<div class="{cls}"><b class="fr num">{d}</b>{dot}<p class="fr-t">{heads[d]}</p>{hb("var(--orange)") if d == 17 else ""}</div>'
    else:
        cells += f'<div class="c future"><b class="fr">{d}</b></div>'
cells += '</div>'
archive = page('法国新闻 · 往期', f'''
<div class="band">{nav()}<div class="head"><div><span class="k">Actualités · 往期</span><h1 style="font-size:46px">Les éditions de décembre</h1><div class="zh">每天一期，按日期翻阅。读过的日子会打上勾。</div></div>
<div class="r"><div class="d">déc. 2026</div><small>‹ 十一月 · 一月 ›</small></div></div></div>
<div class="wall"><div class="gr">
<section class="card">{hb()}{cells}</section>
<aside class="sd">
<div class="card">{hb()}<span class="lab" style="--lc:var(--green)">Mes lectures · 我的阅读</span>
<div class="st"><div><b class="fr num">13</b><small>本月读过的天数</small></div><div><b class="fr num">7</b><small>连续阅读</small></div></div>
<div class="st"><div><b class="fr num">41</b><small>本月新收生词</small></div><div><b class="fr num">12</b><small>收藏文章</small></div></div></div>
<div class="card">{hb()}<span class="lab" style="--lc:var(--orange)">Mes favoris · 我的收藏</span>
{''.join(f'<div class="fv"><span class="fr num">{d}</span><span class="fr-t">{t}</span></div>' for d,t in [('14 déc.','Que mange-t-on à Noël en Provence ?'),('08 déc.','La fête des Lumières commence'),('29 nov.','Le beaujolais nouveau, vraiment ?')])}</div>
<div class="card">{hb()}<span class="lab" style="--lc:var(--blue)">Chercher · 找一篇</span><div class="sb">{ic('search',13)}输入法语或中文关键词{hb()}</div><p class="sub" style="margin-top:8px;line-height:1.7">也可以按篇幅筛选：快讯、头条、长读、音频。</p></div>
</aside></div></div>''', '''
.gr{display:grid;grid-template-columns:1fr 360px;gap:24px}
.wd{display:grid;grid-template-columns:repeat(7,1fr);gap:10px;margin-bottom:8px}.wd span{font-size:15px;color:var(--soft);padding-left:6px}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:10px}
.c{position:relative;min-height:104px;border-radius:14px;padding:10px 12px;background:var(--cream)}
.c b{font-size:22px;line-height:1}.c p{font-size:12.5px;line-height:1.35;margin-top:6px;color:var(--navy)}
.c .ok{position:absolute;right:10px;top:10px;width:20px;height:20px;border-radius:50%;background:#e2efe6;color:var(--green);display:grid;place-items:center}
.c.today{background:#fdf1e6}
.c.future{background:transparent;border:1.5px dashed #ddd5c9}.c.future b{color:#cfc8bd}
.c.empty{background:transparent}
.sd{display:flex;flex-direction:column;gap:20px}
.st{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}.st b{display:block;font-size:34px;line-height:1}.st small{font-family:var(--zh);font-size:12.5px;color:var(--ink2)}
.fv{display:flex;gap:12px;align-items:baseline;padding:9px 0;border-bottom:1px dashed var(--rule)}.fv .num{font-size:14px;white-space:nowrap}.fv .fr-t{font-size:14.5px}
.sb{display:flex;align-items:center;gap:8px;height:38px;padding:0 14px;border-radius:30px;position:relative;margin-top:10px;font-size:12.5px;color:var(--soft);background:var(--cream)}''')

PAGES = {'n1-news-today': today, 'n2-news-article': article, 'n3-news-archive': archive}
