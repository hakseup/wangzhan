"""法国新闻 · 第二版：像一本轻松的法国杂志。不强调更新频率、不打卡；
按文章形式分（Récits 长文 / Brèves 短讯 / Petites histoires 生活小事 / À écouter 音频），学习功能收在文章末尾。"""
from common import ic
from fcommon import hb
from news import CSS, page, nav

SAMPLE = '<span class="tag">示例内容</span>'
CSS2 = CSS + '''
.cap2{font-family:var(--zh);font-size:12px;color:var(--soft)}
.fmt{font-family:var(--fr);font-weight:700;font-size:15px;color:var(--orange)}
.bi{display:inline-flex;align-items:center;gap:4px;font-family:var(--zh);font-size:11.5px;color:var(--soft)}
'''

# ====================================================================== 1 · 板块首页
side = [('Brève', 'Paris : les patinoires d’hiver ouvrent leurs portes', '巴黎冬季溜冰场陆续开放', '2 分钟', 'url(../assets/paris-haze.png) 80% 70%/300%'),
        ('Récit', 'Pourquoi les Français aiment tant les marchés', '法国人为什么这么爱逛集市', '10 分钟', 'url(../assets/arc-haze.png) 15% 95%/300%'),
        ('Brève', 'La galette des rois arrive déjà en boulangerie', '国王饼已经悄悄上架', '2 分钟', 'url(../assets/arc-haze.png) 60% 85%/300%')]
sd = ''.join(f'''<div class="si"><div class="frm" style="--img:{img};width:150px;height:110px;flex-shrink:0"><div class="img"></div>{hb('var(--orange)','thick')}</div>
<div><span class="fmt">{t}</span><h4 class="fr-t">{f}</h4><div class="zh-t" style="font-size:13.5px">{z}</div><span class="cap2">{m}</span></div></div>''' for t, f, z, m, img in side)
stories = [('La bise : combien, et où ?', '贴面礼：亲几下？各地不一样', 'Petite histoire'), ('On ne dit pas « bon appétit » partout', '“祝你胃口好”不是哪里都能说', 'Petite histoire'),
           ('Le dimanche, presque tout est fermé', '周日，几乎所有店都关门', 'Petite histoire'), ('Pourquoi on paie au comptoir', '为什么在吧台点咖啡更便宜', 'Petite histoire')]
st = ''.join(f'<div class="ph2"><span class="q fr">«</span><b class="fr-t">{f}</b><span class="zh-t">{z}</span><span class="cap2" style="margin-top:auto">1 分钟 · 中法对照</span>{hb()}</div>' for f, z, t in stories)
feed = [('Récit', 'Une journée dans un café de quartier', '街角咖啡馆的一天', '9 分钟', 'url(../assets/arc-haze.png) 10% 95%/cover'),
        ('Brève', 'Vacances de Noël : les gares s’attendent à une forte affluence', '圣诞假期，火车站预计客流高峰', '2 分钟', 'url(../assets/paris-haze.png) 50% 85%/cover'),
        ('Récit', 'Montmartre, loin des touristes', '远离游客的蒙马特', '8 分钟', 'url(../assets/paris-haze.png) 75% 20%/cover')]
fd = ''.join(f'''<div class="fc"><div class="frm" style="--img:{img};height:180px"><div class="img"></div>{hb('var(--orange)','thick')}</div><span class="fmt" style="margin:12px 4px 0">{t}</span>
<h4 class="fr-t">{f}</h4><div class="zh-t" style="margin:0 4px;font-size:14px">{z}</div><span class="cap2" style="margin:8px 4px 0">{m}</span></div>''' for t, f, z, m, img in feed)
tabs = ''.join(f'<a class="{"on" if i == 0 else ""}">{t}</a>' for i, t in enumerate(['全部', 'Récits 长文', 'Brèves 短讯', 'Petites histoires 生活小事', 'À écouter 音频']))
home = page('法国新闻 · 首页', f'''
<div class="band">{nav()}<div class="head"><div><span class="k">Actualités · 法国新闻</span><h1>La France, en douceur.</h1><div class="zh">慢慢读懂法国：新闻、生活小事和一点法国人的日常。</div></div>
<div class="r"><span class="mode ft2">{tabs}{hb()}</span></div></div></div>
<div class="wall">
<div class="g1">
<article class="card lead">{hb()}<div class="frm" style="--img:url(../assets/paris-haze.png) 40% 55%/cover;height:400px"><div class="img"></div>{hb('var(--orange)','thick')}</div>
<div class="lt"><div style="display:flex;justify-content:space-between;align-items:center"><span class="fmt">Récit · 长文</span>{SAMPLE}</div>
<h2 class="fr-t">À Strasbourg, le marché de Noël ouvre ses chalets</h2><div class="zh-t" style="font-size:18px">斯特拉斯堡圣诞集市开张</div>
<p class="fr-t chap">Plus de trois cents chalets s’installent au pied de la cathédrale, entre vin chaud et bredele.</p>
<div class="ft"><span class="cap2">4 分钟 · 可听朗读</span><span class="bi">{ic('book',12)} 可切换中法对照</span></div></div></article>
<aside class="card side">{hb()}<span class="lab" style="--lc:var(--navy)">À lire aussi · 也可以读读</span>{sd}</aside></div>
<section class="sec"><div class="sh"><span class="lab" style="--lc:var(--red)">Petites histoires · 生活小事</span><span class="sub">关于在法国生活的小事，一分钟读完</span></div><div class="phs">{st}</div></section>
<section class="sec g2"><div><div class="sh"><span class="lab" style="--lc:var(--navy)">Plus d’articles · 更多文章</span></div><div class="fds">{fd}</div></div>
<aside class="card au2">{hb()}<span class="lab" style="--lc:var(--plum)">À écouter · 听一听</span>
<div class="au"><span class="pb">{ic('play',14)}</span><div><b class="fr-t">Une rue, une histoire : la rue Mouffetard</b><small>一条街，一段故事</small></div><span class="cap2">8 分钟</span></div>
<div class="au"><span class="pb">{ic('play',14)}</span><div><b class="fr-t">Ce que disent les cloches de Notre-Dame</b><small>圣母院的钟声</small></div><span class="cap2">6 分钟</span></div>
<div class="au"><span class="pb">{ic('play',14)}</span><div><b class="fr-t">Le marché d’Aligre, un samedi matin</b><small>阿里格尔集市的周六早晨</small></div><span class="cap2">5 分钟</span></div></aside></section>
<div class="more"><a class="chipb">加载更多文章{hb()}</a></div>
</div>''', CSS2 + '''
.ft2 a{font-size:12.5px!important;padding:5px 12px!important}
.g1{display:grid;grid-template-columns:1fr 440px;gap:22px}
.lead{display:grid;grid-template-columns:1.05fr 1fr;gap:30px;padding:22px}
.lt{display:flex;flex-direction:column;padding:10px 8px 6px 0}
.lt h2{font-size:34px;font-weight:400;line-height:1.22;margin:14px 0 6px}
.chap{font-size:17px;line-height:1.75;margin-top:16px;color:var(--ink2)}
.lt .ft{margin-top:auto;display:flex;gap:16px;align-items:center}
.side{padding:22px 24px}
.si{display:flex;gap:16px;padding:14px 0;border-bottom:1px dashed var(--rule)}.si:last-child{border:0;padding-bottom:0}
.si h4{font-weight:400;font-size:16.5px;line-height:1.35;margin:2px 0}
.sec{margin-top:30px}
.sh{display:flex;align-items:baseline;gap:12px;margin-bottom:14px}
.phs{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.ph2{position:relative;display:flex;flex-direction:column;gap:6px;min-height:150px;padding:18px 20px;border-radius:18px;background:var(--paper)}
.ph2 .q{font-size:34px;line-height:.6;color:var(--orange);height:18px}.ph2 b{font-weight:400;font-size:18px;line-height:1.35}.ph2 .zh-t{font-size:14px}
.g2{display:grid;grid-template-columns:1fr 420px;gap:22px;align-items:start}
.fds{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.fc{display:flex;flex-direction:column;background:var(--paper);border-radius:20px;padding:12px 12px 18px}
.fc h4{font-weight:400;font-size:18px;line-height:1.3;margin:2px 4px 2px}
.au2{padding:22px 24px;margin-top:38px}
.au{display:flex;align-items:center;gap:12px;padding:13px 0;border-bottom:1px dashed var(--rule)}.au:last-child{border:0}
.au .pb{width:38px;height:38px;border-radius:50%;background:var(--navy);color:var(--cream);display:grid;place-items:center;flex-shrink:0}
.au b{display:block;font-weight:400;font-size:15px}.au small{font-size:12px;color:var(--soft)}.au .cap2{margin-left:auto;white-space:nowrap}
.more{display:flex;justify-content:center;margin-top:26px}''')

# ====================================================================== 2 · 文章页
paras = [
    ('Depuis vendredi, plus de trois cents chalets en bois <span class="x">se sont installés</span> autour de la cathédrale de Strasbourg. Le soir, les guirlandes s’allument et la place sent la cannelle.',
     '自周五起，三百多个木屋摊位在斯特拉斯堡大教堂周围摆开。傍晚灯串亮起，整个广场都是肉桂的香味。'),
    ('Les visiteurs y trouvent du <span class="x">vin chaud</span>, des bredele — ces petits biscuits alsaciens — et des décorations <span class="x">faites à la main</span>.',
     '游客可以在这里买到热红酒、bredele（阿尔萨斯小饼干），还有各种手工装饰。'),
    ('Pour <span class="x">éviter la foule</span>, les habitants conseillent de venir tôt le matin, <span class="x">en semaine</span>. « Le samedi soir, on ne peut plus avancer », sourit une commerçante.',
     '想避开人潮，当地人建议工作日一早来。“周六晚上根本挤不动。”一位摊主笑着说。'),
    ('Le marché, l’un des plus anciens d’Europe, reste ouvert jusqu’à <span class="x">la veille de Noël</span>.',
     '这个欧洲历史最悠久的集市之一，会一直开到平安夜。'),
]
pp = ''.join(f'<div class="pa"><p class="fr-t f">{f}</p><p class="zh-t z">{z}</p></div>' for f, z in paras)
exps = [('s’installer', '（摊位）摆开'), ('le vin chaud', '热红酒'), ('fait à la main', '手工制作的'), ('éviter la foule', '避开人群'), ('en semaine', '工作日'), ('la veille de Noël', '平安夜')]
el = ''.join(f'<div class="e"><b class="fr-t">{a}</b><span class="zh-t">{b}</span></div>' for a, b in exps)
more = [('Récit', 'Pourquoi les Français aiment tant les marchés', '法国人为什么这么爱逛集市'), ('Petite histoire', 'La bise : combien, et où ?', '贴面礼：亲几下？'), ('Brève', 'La galette des rois arrive déjà en boulangerie', '国王饼已经悄悄上架')]
mr = ''.join(f'<div class="mo"><span class="fmt">{t}</span><b class="fr-t">{f}</b><span class="zh-t">{z}</span></div>' for t, f, z in more)
article = page('法国新闻 · 文章', f'''
<div class="band" style="padding-bottom:16px">{nav()}<div class="head"><span class="k">Actualités › Récit</span></div></div>
<div class="wall"><div class="paper">{hb()}
<div class="bar2"><span class="mode"><a>法文</a><a class="on">中法对照</a>{hb()}</span><span class="tl">{ic('play',12)} 听朗读</span><span class="tl">{ic('type',13)} 字号</span><span class="tl">{ic('bookmark',13)} 收藏</span><span style="margin-left:auto">{SAMPLE}</span></div>
<span class="fmt">Récit · 长文 · 4 分钟</span>
<h1 class="fr-t">À Strasbourg, le marché de Noël ouvre ses chalets</h1><div class="zh-t" style="font-size:20px;margin:6px 0 20px">斯特拉斯堡圣诞集市开张</div>
<div class="frm" style="--img:url(../assets/paris-haze.png) 40% 60%/cover;height:300px"><div class="img"></div>{hb('var(--orange)','thick')}</div>
<div class="cap2" style="margin:8px 4px 0">图：塞纳河畔的冬日早晨（示意图片）</div>
<div class="body">{pp}</div>
<div class="pop">{hb(None,'thick')}<b class="fr">fait à la main</b><div class="zh-t" style="color:var(--navy)">手工制作的</div><span class="cap2">{ic('volume',12)} 发音 · ＋ 生词本</span></div>
<p class="hint">点任意一个词可以查释义；带虚线的是文中值得记的表达。</p>

<details class="learn" open><summary><span class="fr">Pour aller plus loin</span><span class="zh-t">顺便学点法语</span><span class="cap2" style="margin-left:auto">本文表达 · 小知识 · 读后一问　收起 ▴</span></summary>
<div class="lg3"><div><h5 class="zh-t">本文表达</h5>{el}<a class="cap2" style="display:inline-block;margin-top:8px">＋ 全部加入生词本</a></div>
<div><h5 class="zh-t">小知识</h5><p class="zh-t" style="font-size:14px;line-height:1.85"><b class="fr-t">bredele</b> 是阿尔萨斯方言里的圣诞小饼干，很多家庭每年 12 月要烤好几种，装在铁盒里送给邻居。</p></div>
<div><h5 class="zh-t">读后一问</h5><p class="fr-t" style="font-size:15px;margin-bottom:8px">Quand faut-il venir pour éviter la foule ?</p>
<div class="op">A. Le samedi soir</div><div class="op on">B. Tôt le matin, en semaine {ic('check',12)}</div><div class="op">C. La veille de Noël</div></div></div></details>

<div class="nx"><span class="lab" style="--lc:var(--navy)">À lire ensuite · 接着读</span><div class="mos">{mr}</div></div>
</div></div>''', CSS2 + '''
.paper{position:relative;max-width:900px;margin:0 auto;background:var(--paper);border-radius:24px;padding:34px 70px 40px}
.bar2{display:flex;align-items:center;gap:18px;padding-bottom:16px;margin-bottom:22px;border-bottom:1px dashed var(--rule)}
.bar2 .tl{display:flex;gap:5px;align-items:center;font-family:var(--zh);font-size:13px;color:var(--ink2)}
.paper h1{font-size:40px;font-weight:400;line-height:1.2;margin-top:8px}
.body{margin-top:22px}
.pa{margin-bottom:22px}.pa .f{font-size:20px;line-height:1.8}.pa .z{font-size:15px;line-height:1.85;margin-top:4px;color:#8a8794}
.x{border-bottom:1.5px dashed #d79a7c}
.pop{position:absolute;left:150px;top:838px;width:240px;background:var(--paper);border-radius:14px;padding:12px 16px;box-shadow:0 12px 26px #28264414;z-index:3}
.pop b{display:block;font-size:22px;color:var(--navy)}
.hint{font-family:var(--zh);font-size:12.5px;color:var(--faint);text-align:center;margin:6px 0 26px}
.learn{border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);padding:4px 0 18px}
.learn summary{list-style:none;display:flex;align-items:baseline;gap:12px;padding:14px 0;cursor:pointer}
.learn summary .fr{font-size:18px;color:var(--green)}.learn summary .zh-t{font-size:15px;color:var(--navy)}
.lg3{display:grid;grid-template-columns:1.1fr 1fr 1fr;gap:34px}
.lg3 h5{font-size:14px;font-weight:400;color:var(--soft);margin-bottom:6px}
.e{display:flex;justify-content:space-between;padding:5px 0;border-bottom:1px dotted var(--rule)}.e b{font-weight:400;font-size:14.5px}.e span{font-size:13px}
.op{font-family:var(--serif);font-size:13.5px;padding:6px 10px;border-radius:10px;color:var(--ink2);display:flex;gap:6px;align-items:center}.op.on{background:#eef4ef;color:var(--green)}
.nx{margin-top:26px}.mos{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:10px}
.mo{display:flex;flex-direction:column;gap:2px;padding:14px 16px;border-radius:16px;background:var(--cream)}.mo b{font-weight:400;font-size:16px;line-height:1.35}.mo .zh-t{font-size:13px}''')

PAGES = {'n4-news-home': home, 'n5-news-article': article}
