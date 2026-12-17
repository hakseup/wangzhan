"""系统学习：先按内容分类（语法 / 词汇 / 变位 / 发音），难度只作为每个知识点的标签和可选筛选。"""
from common import ic
from fcommon import hb
from news import CSS, page

NAVS = [('首页', 'Accueil'), ('系统学习', 'Apprendre'), ('法国新闻', 'Actualités'), ('题库练习', 'S’exercer'), ('找老师', 'Professeurs')]


def nav(on=1):
    links = ''.join(f'<a class="{"on" if i == on else ""}">{z}<i>{f}</i></a>' for i, (z, f) in enumerate(NAVS))
    return f'''<header class="nav"><a class="brand"><img src="../assets/hutao-logo.png" alt=""><span><b>胡桃法语</b><small>Maison Noix</small></span></a>
<nav class="links">{links}</nav><span class="search">{ic('search',14)}搜索语法、词汇、动词{hb()}</span><span class="me">M{hb()}</span></header>'''


def lv(l, mine=False):
    return f'<span class="lv{" mine" if mine else ""}">{l}{hb("var(--orange)" if mine else "#bfb6aa")}</span>'


MY = 'B1'
LCSS = '''
.lv{position:relative;display:inline-grid;place-items:center;min-width:40px;height:26px;padding:0 8px;border-radius:20px;font-family:var(--fr);font-weight:700;font-size:14px;color:var(--ink2);white-space:nowrap}
.lv.mine{color:var(--orange);background:#fdf1e6}
.st{font-family:var(--zh);font-size:12px;white-space:nowrap}
.st.done{color:var(--green)}.st.now{color:var(--orange)}.st.todo{color:var(--faint)}
.myl{display:inline-flex;align-items:center;gap:8px;height:34px;padding:0 6px 0 16px;border-radius:30px;position:relative;background:var(--paper);font-family:var(--zh);font-size:14px}
.myl a{font-size:12px;color:var(--soft);padding:0 10px}
'''

# ====================================================================== 1 · 系统学习首页
cats = [('book', 'Grammaire', '语法', '从冠词到虚拟式，按语法体系排好的 64 个知识点。', '64 个知识点', 'A1 – C2', 'var(--green)', 23),
        ('layers', 'Vocabulaire', '主题词汇', '按生活场景组织的 10 个词汇单元，约 1 570 词。', '10 个场景', 'A1 – C1', 'var(--blue)', 31),
        ('repeat', 'Conjugaison', '动词变位', '120 个常用动词，所有时态的变位表和速练。', '120 个动词', 'A1 – C1', 'var(--plum)', 48),
        ('mic', 'Phonétique', '语音发音', '音素、连读、联诵和语调，每节附跟读录音。', '36 节', 'A1 – B2', 'var(--red)', 12)]
cc = ''.join(f'''<div class="card cat">{hb()}<span class="ico" style="color:{c}">{ic(i,20)}</span><span class="lab" style="--lc:{c}">{fr}</span><h3 class="h2">{zh}</h3><p class="sub">{d}</p>
<div class="ft"><span class="zh-t">{n}</span><span class="rg fr">{r}</span></div><div class="bar" style="--bcol:{c}"><span style="width:{p}%"></span></div><small class="sub">已学 {p}%</small></div>''' for i, fr, zh, d, n, r, c, p in cats)
sug = [('语法', 'Les pronoms y et en', '副代词 y 和 en', 'B1'), ('变位', 'Le conditionnel présent', '条件式现在时', 'B1'), ('词汇', 'La ville · se déplacer', '城市出行', 'B1'), ('语法', 'Le discours rapporté', '间接引语', 'B1')]
sg = ''.join(f'<div class="sg"><span class="pill ghost">{c}{hb("#cfc6bb")}</span><div><b class="fr-t">{f}</b><span class="zh-t">{z}</span></div>{lv(l, l == MY)}<span class="go">{ic("arrowup",14)}</span></div>' for c, f, z, l in sug)
levels = [('A1', '入门', '会说简单的自我介绍和日常句子'), ('A2', '基础', '能应付购物、问路等日常场景'), ('B1', '进阶', '能讲经历、表达看法和计划'), ('B2', '中高级', '能读懂新闻、有条理地论证'), ('C1', '高级', '能读长文、写正式文章'), ('C2', '精通', '接近母语者的理解和表达')]
lg = ''.join(f'<div class="lgi">{lv(l, l == MY)}<div><b class="zh-t" style="color:var(--navy)">{a}</b><small class="sub">{b}</small></div></div>' for l, a, b in levels)
home = page('系统学习 · 首页', f'''
<div class="band">{nav()}<div class="head"><div><span class="k">Apprendre · 系统学习</span><h1>Pas à pas.</h1><div class="zh">先选想学的内容，每个知识点都标了难度。</div></div>
<div class="r"><span class="myl">我的水平 <b class="fr" style="color:var(--orange);font-size:18px">B1</b><a>修改</a>{hb()}</span><small style="margin-top:8px">只用来推荐，不会隐藏其他难度的内容</small></div></div></div>
<div class="wall">
<div class="cats">{cc}</div>
<div class="g2">
<section class="card">{hb()}<span class="lab" style="--lc:var(--green)">Reprendre · 继续学习</span>
<div class="rp"><div><span class="pill ghost" style="margin-bottom:8px">语法 · 语式{hb("#cfc6bb")}</span><h3 class="fr-t">Le subjonctif présent</h3><div class="zh-t" style="font-size:16px">虚拟式现在时</div></div>{lv('B1', True)}
<div class="rr"><div class="bar" style="--bcol:var(--green);width:220px"><span style="width:60%"></span></div><small class="sub">第 3 / 5 节 · 配套练习 6 / 10</small><a class="chipb on" style="margin-top:10px">继续 {ic('arrow',12)}</a></div></div>
<div style="margin-top:18px"><span class="lab" style="--lc:var(--orange)">Pour toi · 适合你的下一步</span><span class="sub" style="margin-left:8px">按你的水平推荐，来自不同分类</span><div style="margin-top:6px">{sg}</div></div></section>
<aside class="card">{hb()}<span class="lab" style="--lc:var(--navy)">Les niveaux · 难度标签说明</span><p class="sub" style="margin:6px 0 10px">按欧洲语言共同参考框架。橙色是你当前的水平。</p>{lg}</aside></div>
</div>''', LCSS + '''
.cats{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.cat{display:flex;flex-direction:column;padding:24px 26px}
.cat .ico{width:48px;height:48px;border-radius:50%;display:grid;place-items:center;background:var(--cream);margin-bottom:14px}
.cat .sub{min-height:40px;line-height:1.6}
.cat .ft{display:flex;justify-content:space-between;align-items:baseline;margin:16px 0 8px;font-size:15px}
.cat .rg{font-size:17px;color:var(--ink2)}
.cat small{margin-top:6px;font-size:12px}
.g2{display:grid;grid-template-columns:1fr 400px;gap:20px;margin-top:22px}
.rp{display:flex;align-items:center;gap:22px;margin-top:12px;padding:18px 22px;border-radius:16px;background:#f3f7f1}
.rp h3{font-weight:400;font-size:26px}.rp .rr{margin-left:auto;display:flex;flex-direction:column;align-items:flex-end;gap:6px}
.sg{display:flex;align-items:center;gap:16px;padding:12px 0;border-bottom:1px dashed var(--rule)}.sg:last-child{border:0}
.sg b{font-weight:400;font-size:17px;margin-right:10px}.sg .zh-t{font-size:14px}.sg .lv{margin-left:auto}.sg .go{color:var(--soft)}
.lgi{display:flex;align-items:center;gap:14px;padding:9px 0;border-bottom:1px dashed var(--rule)}.lgi:last-child{border:0}.lgi small{display:block;font-size:12px}''')

# ====================================================================== 2 · 语法目录
chapters = [('Noms et articles', '名词与冠词', 6), ('Pronoms', '代词', 9), ('Les temps de l’indicatif', '直陈式时态', 10),
            ('Les modes', '语式', 8), ('Adjectifs et adverbes', '形容词与副词', 7), ('La négation et l’interrogation', '否定与疑问', 6),
            ('La phrase complexe', '复合句', 12), ('Prépositions et connecteurs', '介词与连接词', 6)]
side = ''.join(f'<a class="{"on" if i == 2 else ""}"><span class="fr-t">{f}</span><small class="zh-t">{z} · {n}</small>{hb("var(--orange)") if i == 2 else ""}</a>' for i, (f, z, n) in enumerate(chapters))
sec = [('Les temps de l’indicatif', '直陈式时态', [
           ('Le présent', '现在时', 'A1', 'done'), ('Le passé composé', '复合过去时', 'A2', 'done'), ('L’imparfait', '未完成过去时', 'A2', 'done'),
           ('Imparfait ou passé composé ?', '未完成过去时还是复合过去时', 'B1', 'done'), ('Le plus-que-parfait', '愈过去时', 'B1', 'now'),
           ('Le futur simple et le futur proche', '简单将来时与最近将来时', 'A2', 'done'), ('Le futur antérieur', '先将来时', 'B2', 'todo'), ('Le passé simple (lecture)', '简单过去时（读懂即可）', 'C1', 'todo')]),
       ('Les modes', '语式', [
           ('Le conditionnel présent', '条件式现在时', 'B1', 'now'), ('Le conditionnel passé', '条件式过去时', 'B2', 'todo'),
           ('Le subjonctif présent', '虚拟式现在时', 'B1', 'now'), ('Subjonctif après les conjonctions', '连词后的虚拟式（bien que, pour que…）', 'B2', 'todo'),
           ('Subjonctif ou indicatif ?', '虚拟式还是直陈式', 'B2', 'todo'), ('L’impératif', '命令式', 'A2', 'done')])]
stn = {'done': '已学完', 'now': '学习中', 'todo': '未开始'}
body = ''
n = 0
for f, z, items in sec:
    rows = ''
    for a, b, l, s in items:
        n += 1
        rows += f'<div class="kp"><span class="no fr">{n:02d}</span><div class="tt"><b class="fr-t">{a}</b><span class="zh-t">{b}</span></div>{lv(l, l == MY)}<span class="st {s}">{stn[s]}</span><span class="tm sub">{ic("clock",12)} 15 分钟</span><span class="go">{ic("chev",14)}</span></div>'
    body += f'<div class="sec"><div class="sh"><span class="lab" style="--lc:var(--green)">{f}</span><b class="zh-t" style="color:var(--navy);font-size:20px">{z}</b><span class="sub" style="margin-left:auto">{len(items)} 个知识点</span></div>{rows}</div>'
filt = ''.join(f'<a class="{"on" if l == "全部" else ""}">{l}</a>' for l in ['全部', 'A1', 'A2', 'B1', 'B2', 'C1', 'C2'])
gram = page('系统学习 · 语法', f'''
<div class="band" style="padding-bottom:20px">{nav()}<div class="head"><div><span class="k">Apprendre › Grammaire</span><h1 style="font-size:46px">La grammaire.</h1><div class="zh">分级语法 · 8 个章节 · 64 个知识点，按语法体系排列。</div></div>
<div class="r"><div class="d">23%</div><small>已学 15 / 64 个知识点</small></div></div></div>
<div class="wall"><div class="gg">
<aside class="card toc">{hb()}<span class="lab" style="--lc:var(--green)">Chapitres · 章节</span><div class="tl">{side}</div></aside>
<section class="card">{hb()}
<div class="tb"><span class="sb">{ic('search',13)}搜索知识点，例如 « dont »、虚拟式{hb()}</span>
<span class="sub" style="margin-left:auto">难度筛选</span><span class="mode fl">{filt}{hb()}</span><label class="chk"><i>{ic('check',11)}</i>标出适合我的</label></div>
{body}</section></div></div>''', LCSS + '''
.gg{display:grid;grid-template-columns:300px 1fr;gap:22px;align-items:start}
.toc{padding:22px 18px}
.tl{margin-top:10px;display:flex;flex-direction:column;gap:2px}
.tl a{position:relative;display:block;padding:10px 12px;border-radius:12px}
.tl a .fr-t{display:block;font-size:15px}.tl a small{font-size:12.5px}
.tl a.on{background:#fdf1e6}
.tb{display:flex;align-items:center;gap:12px;margin-bottom:10px}
.sb{display:flex;align-items:center;gap:8px;height:38px;width:320px;padding:0 14px;border-radius:30px;position:relative;font-size:12.5px;color:var(--soft);background:var(--cream)}
.fl a{font-family:var(--fr)!important;font-weight:700;font-size:14px!important;padding:4px 12px!important}
.chk{display:flex;align-items:center;gap:6px;font-family:var(--zh);font-size:13px}.chk i{width:18px;height:18px;border-radius:5px;background:var(--orange);color:#fff;display:grid;place-items:center}
.sec{margin-top:16px}
.sh{display:flex;align-items:baseline;gap:12px;padding:8px 0 10px;border-bottom:1.5px solid var(--navy)}
.kp{display:grid;grid-template-columns:44px 1fr 60px 70px 90px 20px;align-items:center;gap:12px;padding:12px 4px;border-bottom:1px dashed var(--rule)}
.kp .no{font-size:15px;color:var(--faint)}
.kp b{font-weight:400;font-size:17px;margin-right:12px}.kp .zh-t{font-size:14px}
.kp .tm{display:flex;gap:5px;align-items:center;font-size:12px}.kp .go{color:var(--soft)}''')

# ====================================================================== 3 · 主题词汇
units = [('La vie quotidienne', '日常生活', 180, 'A1 – A2', 80), ('La ville et les transports', '城市与出行', 160, 'A2 – B1', 45),
         ('Le travail', '工作与职场', 170, 'A2 – B2', 30), ('L’éducation', '教育', 150, 'B1 – B2', 52), ('La santé', '健康', 140, 'A2 – B2', 10),
         ('L’environnement', '环境', 150, 'B1 – C1', 55), ('Médias et numérique', '媒体与数字生活', 160, 'B1 – C1', 18), ('Culture et loisirs', '文化与休闲', 150, 'A2 – B2', 0),
         ('Sentiments et relations', '情感与人际', 140, 'A2 – B2', 0), ('Société et politique', '社会与政治', 170, 'B2 – C1', 0)]
uh = ''.join(f'<div class="un{" on" if i == 1 else ""}"><b class="fr-t">{f}</b><span class="zh-t">{z}</span><div class="um"><span class="sub">{c} 词</span><span class="fr rg">{r}</span></div><div class="bar" style="--bcol:var(--blue)"><span style="width:{p}%"></span></div></div>' for i, (f, z, c, r, p) in enumerate(units))
words = [('le métro', 'n.m.', '地铁', 'A1', 'k'), ('un billet', 'n.m.', '车票', 'A1', 'k'), ('la correspondance', 'n.f.', '换乘', 'A2', 'k'), ('un embouteillage', 'n.m.', '堵车', 'B1', 'l'),
         ('les heures de pointe', 'loc.', '上下班高峰', 'B1', 'l'), ('la piste cyclable', 'n.f.', '自行车道', 'B1', 'n'), ('le covoiturage', 'n.m.', '拼车', 'B1', 'n'),
         ('la voirie', 'n.f.', '市政道路', 'B2', 'n'), ('l’étalement urbain', 'n.m.', '城市蔓延', 'C1', 'n')]
wst = {'k': '<span class="st done">已掌握</span>', 'l': '<span class="st now">学习中</span>', 'n': '<span class="st todo">新词</span>'}
wr = ''.join(f'<div class="wd"><b class="fr-t">{w}</b><span class="it sub">{p}</span><span class="zh-t">{m}</span>{lv(l, l == MY)}{wst[s]}<span class="sub">{ic("volume",14)}</span></div>' for w, p, m, l, s in words)
vocab = page('系统学习 · 主题词汇', f'''
<div class="band" style="padding-bottom:20px">{nav()}<div class="head"><div><span class="k">Apprendre › Vocabulaire</span><h1 style="font-size:46px">Les mots, par scène.</h1><div class="zh">按生活场景组织，每个词都标了难度。</div></div>
<div class="r"><div class="d">1 570</div><small>个词 · 10 个场景 · 已掌握 412</small></div></div></div>
<div class="wall"><div class="gv">
<aside class="card units">{hb()}<span class="lab">Scènes · 场景</span>{uh}</aside>
<section class="card">{hb()}<div class="vh"><div><span class="lab">La ville et les transports</span><h2 class="h2">城市与出行</h2><p class="sub">160 词 · 难度 A2 – B1 为主 · 已掌握 45%</p></div>
<div style="margin-left:auto;display:flex;gap:10px"><a class="chipb on">{ic('cards',13)} 记忆卡片</a><a class="chipb">{ic('target',13)} 配套练习{hb()}</a></div></div>
<div class="tb2"><span class="mode fl">{filt}{hb()}</span><span class="sub" style="margin-left:auto">排序：从易到难 {ic('chevd',11)}</span></div>
<div class="wh"><span>单词 / 表达</span><span>词性</span><span>释义</span><span>难度</span><span>状态</span><span></span></div>{wr}</section></div></div>''', LCSS + '''
.gv{display:grid;grid-template-columns:330px 1fr;gap:22px;align-items:start}
.units{display:flex;flex-direction:column;gap:2px;padding:20px 16px}
.un{position:relative;border-radius:12px;padding:9px 12px}
.un b{display:block;font-weight:400;font-size:15.5px}.un .zh-t{font-size:13px}
.un .um{display:flex;justify-content:space-between;align-items:baseline;margin:2px 0 4px}.un b{display:inline!important;margin-right:8px}.un .rg{font-size:14px;color:var(--ink2)}
.un .bar{height:5px}.un.on{background:#fdf6ef}
.vh{display:flex;align-items:flex-end;gap:20px;margin-bottom:14px}
.tb2{display:flex;align-items:center;margin-bottom:8px}
.fl a{font-family:var(--fr)!important;font-weight:700;font-size:14px!important;padding:4px 12px!important}
.wh,.wd{display:grid;grid-template-columns:1.4fr 60px 1fr 60px 70px 24px;gap:12px;align-items:center}
.wh{font-family:var(--zh);font-size:12px;color:var(--soft);padding:10px 4px;border-bottom:1.5px solid var(--navy)}
.wd{padding:12px 4px;border-bottom:1px dashed var(--rule)}.wd b{font-weight:400;font-size:17px}.wd .zh-t{font-size:15px;color:var(--navy)}
.it{font-style:italic;font-family:var(--serif)}''')

PAGES = {'l1-learn-home': home, 'l2-learn-grammar': gram, 'l3-learn-vocabulary': vocab}
