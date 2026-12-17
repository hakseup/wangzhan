"""系统学习（续）：动词变位、语音发音、知识点详情。同样按内容组织，难度只作为标签。"""
from common import ic
from fcommon import hb
from news import page
from learn2 import nav, lv, LCSS, MY

FILT = ''.join(f'<a class="{"on" if l == "全部" else ""}">{l}</a>' for l in ['全部', 'A1', 'A2', 'B1', 'B2', 'C1', 'C2'])
XCSS = LCSS + '''
.fl a{font-family:var(--fr)!important;font-weight:700;font-size:14px!important;padding:4px 12px!important}
.sb{display:flex;align-items:center;gap:8px;height:38px;padding:0 14px;border-radius:30px;position:relative;font-size:12.5px;color:var(--soft);background:var(--cream)}
'''

# ====================================================================== 4 · 动词变位
groups = [('Verbes du 1er groupe', '第一组 · -er 结尾', [('parler', '说话', 'A1'), ('aimer', '喜欢', 'A1'), ('manger', '吃', 'A1'), ('commencer', '开始', 'A2'), ('appeler', '叫', 'A2')]),
          ('Verbes du 2e groupe', '第二组 · -ir 结尾', [('finir', '结束', 'A1'), ('choisir', '选择', 'A2'), ('réussir', '成功', 'A2')]),
          ('Verbes du 3e groupe', '第三组 · 不规则', [('être', '是', 'A1'), ('avoir', '有', 'A1'), ('aller', '去', 'A1'), ('faire', '做', 'A1'), ('prendre', '拿；乘坐', 'A1'), ('pouvoir', '能够', 'A1'), ('venir', '来', 'A1'), ('craindre', '害怕', 'B2')])]
gl = ''
for f, z, vs in groups:
    gl += f'<div class="gh"><span class="fr-t">{f}</span><small class="zh-t">{z}</small></div>'
    gl += ''.join(f'<div class="vb{" on" if v == "prendre" else ""}"><b class="fr-t">{v}</b><span class="zh-t">{m}</span>{lv(l, l == MY)}{hb("var(--orange)") if v == "prendre" else ""}</div>' for v, m, l in vs)
P = ['je', 'tu', 'il / elle', 'nous', 'vous', 'ils / elles']
tenses = [('Présent', '现在时', 'A1', ['prends', 'prends', 'prend', 'prenons', 'prenez', 'prennent'], 'done'),
          ('Passé composé', '复合过去时', 'A2', ['ai pris', 'as pris', 'a pris', 'avons pris', 'avez pris', 'ont pris'], 'done'),
          ('Imparfait', '未完成过去时', 'A2', ['prenais', 'prenais', 'prenait', 'prenions', 'preniez', 'prenaient'], 'done'),
          ('Futur simple', '简单将来时', 'A2', ['prendrai', 'prendras', 'prendra', 'prendrons', 'prendrez', 'prendront'], 'done'),
          ('Conditionnel présent', '条件式现在时', 'B1', ['prendrais', 'prendrais', 'prendrait', 'prendrions', 'prendriez', 'prendraient'], 'now'),
          ('Subjonctif présent', '虚拟式现在时', 'B1', ['prenne', 'prennes', 'prenne', 'prenions', 'preniez', 'prennent'], 'now'),
          ('Plus-que-parfait', '愈过去时', 'B1', ['avais pris', 'avais pris', 'avait pris', 'avions pris', 'aviez pris', 'avaient pris'], 'todo'),
          ('Passé simple', '简单过去时', 'C1', ['pris', 'pris', 'prit', 'prîmes', 'prîtes', 'prirent'], 'todo')]
stn = {'done': '已学', 'now': '学习中', 'todo': '未学'}
tb = ''
for f, z, l, forms, s in tenses:
    rows = ''.join(f'<div class="r"><span class="p">{p}</span><b class="fr-t{" irr" if i in (3, 4, 5) and f in ("Présent", "Subjonctif présent") else ""}">{x}</b></div>' for i, (p, x) in enumerate(zip(P, forms)))
    tb += f'<div class="tn{" mine" if l == MY else ""}"><div class="th"><div><span class="fr-t">{f}</span><small class="zh-t">{z}</small></div>{lv(l, l == MY)}</div>{rows}<span class="st {s}">{stn[s]}</span></div>'
conj = page('系统学习 · 动词变位', f'''
<div class="band" style="padding-bottom:20px">{nav()}<div class="head"><div><span class="k">Apprendre › Conjugaison</span><h1 style="font-size:46px">Conjuguer sans peur.</h1><div class="zh">120 个常用动词，按动词组排列；难度标在每个时态上。</div></div>
<div class="r"><div class="d">48%</div><small>已掌握 58 / 120 个动词</small></div></div></div>
<div class="wall"><div class="gc">
<aside class="card vl">{hb()}<div class="sb">{ic('search',13)}查一个动词，例如 « prendre »{hb()}</div>{gl}<a class="sub" style="display:block;margin-top:10px">查看全部 120 个动词 ›</a></aside>
<section class="card">{hb()}<div class="vh"><div><span class="lab" style="--lc:var(--plum)">Verbe du 3e groupe · 不规则动词</span><h2 class="fr-t" style="font-size:46px;font-weight:400;line-height:1.1">prendre</h2>
<div class="zh-t" style="font-size:16px">拿；乘坐；吃喝 · 同类变位：apprendre, comprendre, surprendre</div></div>
<div style="margin-left:auto;display:flex;flex-direction:column;align-items:flex-end;gap:10px"><span class="mode fl">{FILT}{hb()}</span><div style="display:flex;gap:10px"><a class="chipb">{ic('volume',13)} 听全部{hb()}</a><a class="chipb on">{ic('target',13)} 变位速练</a></div></div></div>
<div class="note">{ic('spark',14)} 橙色是你当前水平 <b class="fr" style="color:var(--orange)">B1</b> 该掌握的时态；下划线是这个动词的不规则形式。</div>
<div class="tg">{tb}</div></section></div></div>''', XCSS + '''
.gc{display:grid;grid-template-columns:320px 1fr;gap:22px;align-items:start}
.vl{padding:20px 16px}
.gh{margin:16px 6px 6px;display:flex;align-items:baseline;gap:8px}.gh .fr-t{font-size:15px;color:var(--plum)}.gh small{font-size:12px}
.vb{position:relative;display:grid;grid-template-columns:1fr auto auto;gap:10px;align-items:center;padding:7px 10px;border-radius:12px}
.vb b{font-weight:400;font-size:16px}.vb .zh-t{font-size:12.5px}.vb.on{background:#fdf1e6}
.vh{display:flex;align-items:flex-end;gap:20px}
.note{display:flex;gap:8px;align-items:center;margin:16px 0 14px;font-size:13px;color:var(--ink2);font-family:var(--zh)}
.tg{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.tn{position:relative;border-radius:16px;padding:14px 16px 12px;background:var(--cream)}
.tn.mine{background:#fdf1e6}
.tn .th{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:8px;gap:8px}
.tn .th .fr-t{display:block;font-size:15.5px}.tn .th small{font-size:12px}
.tn .r{display:flex;gap:8px;align-items:baseline;padding:3px 0}.tn .p{width:64px;font-size:12px;color:var(--soft);font-family:var(--serif);font-style:italic}
.tn .r b{font-weight:400;font-size:15px}.tn .irr{border-bottom:2px solid var(--orange)}
.tn .st{display:block;margin-top:6px;text-align:right}''')

# ====================================================================== 5 · 语音发音
ph_groups = [('Les voyelles orales', '口腔元音', 12, 'A1 – A2'), ('Les voyelles nasales', '鼻化元音', 4, 'A1 – A2'), ('Les semi-voyelles', '半元音', 3, 'A2'),
             ('Les consonnes', '辅音', 9, 'A1 – B1'), ('Liaison et enchaînement', '联诵与连读', 4, 'A2 – B2'), ('L’intonation', '语调', 4, 'B1 – C1')]
pg = ''.join(f'<div class="pgi{" on" if i == 1 else ""}"><span class="fr-t">{f}</span><small class="zh-t">{z} · {n} 节</small><span class="fr rg">{r}</span>{hb("var(--orange)") if i == 1 else ""}</div>' for i, (f, z, n, r) in enumerate(ph_groups))
nas = [('ɑ̃', 'an · en · am · em', ['enfant', 'temps', 'chambre'], 'A1', 'done'), ('ɔ̃', 'on · om', ['bonjour', 'nombre', 'maison'], 'A1', 'done'),
       ('ɛ̃', 'in · ain · ein · un', ['vin', 'pain', 'plein', 'lundi'], 'A2', 'now'), ('ɑ̃ / ɔ̃ / ɛ̃', '三个鼻音对比', ['vent · vont · vin', 'blanc · blond · brin'], 'B1', 'todo')]
nl = ''.join(f'''<div class="snd"><span class="ipa">[{s}]</span><div class="sm"><div class="sp zh-t">拼写：<b class="fr-t">{sp}</b></div><div class="ws">{"".join(f'<span class="w fr-t">{w}{hb("#cfc6bb")}</span>' for w in ws)}</div></div>{lv(l, l == MY)}<span class="st {st}">{ {"done":"已学","now":"学习中","todo":"未学"}[st] }</span><span class="pl">{ic('play',13)}</span></div>''' for s, sp, ws, l, st in nas)
phon = page('系统学习 · 语音发音', f'''
<div class="band" style="padding-bottom:20px">{nav()}<div class="head"><div><span class="k">Apprendre › Phonétique</span><h1 style="font-size:46px">Bien prononcer.</h1><div class="zh">按音的类型排列，每节都有跟读录音；难度标在每一节上。</div></div>
<div class="r"><div class="d">12%</div><small>已学 4 / 36 节</small></div></div></div>
<div class="wall"><div class="gp">
<aside class="card pgs">{hb()}<span class="lab" style="--lc:var(--red)">Les sons · 发音分类</span>{pg}</aside>
<section class="card">{hb()}<div class="vh"><div><span class="lab" style="--lc:var(--red)">Les voyelles nasales</span><h2 class="h2">鼻化元音</h2><p class="sub">发音时让气流同时从口腔和鼻腔出来。法语有 3 个常用鼻化元音。</p></div><span class="mode fl" style="margin-left:auto">{FILT}{hb()}</span></div>
<div class="lst">{nl}</div>
<div class="rec">{ic('mic',16)}<div><b class="zh-t" style="color:var(--navy)">跟读练习</b><span class="sub">录一句 « Un bon vin blanc »，和原声对比</span></div><a class="chipb on" style="margin-left:auto">{ic('mic',12)} 开始录音</a></div></section></div></div>''', XCSS + '''
.gp{display:grid;grid-template-columns:320px 1fr;gap:22px;align-items:start}
.pgs{padding:20px 16px}
.pgi{position:relative;display:grid;grid-template-columns:1fr auto;padding:10px 12px;border-radius:12px;margin-top:4px}
.pgi .fr-t{font-size:15.5px}.pgi small{grid-column:1;font-size:12.5px}.pgi .rg{grid-row:1/3;grid-column:2;align-self:center;font-size:15px;color:var(--ink2)}
.pgi.on{background:#fdf1e6}
.vh{display:flex;align-items:flex-end;gap:20px;margin-bottom:10px}
.snd{display:grid;grid-template-columns:120px 1fr 60px 60px 40px;gap:14px;align-items:center;padding:16px 4px;border-bottom:1px dashed var(--rule)}
.ipa{font-family:var(--serif);font-size:36px;color:var(--red)}
.sp{font-size:13px}.sp b{font-weight:400;font-size:15px}
.ws{display:flex;gap:8px;margin-top:8px;flex-wrap:wrap}.w{position:relative;padding:4px 12px;border-radius:20px;font-size:15px}
.pl{width:36px;height:36px;border-radius:50%;background:var(--navy);color:var(--cream);display:grid;place-items:center}
.rec{display:flex;align-items:center;gap:14px;margin-top:18px;padding:16px 20px;border-radius:16px;background:var(--cream);color:var(--red)}
.rec .sub{display:block;font-size:12.5px}''')

# ====================================================================== 6 · 知识点详情
same = [('Le conditionnel présent', '条件式现在时', 'B1', 'now'), ('Le conditionnel passé', '条件式过去时', 'B2', 'todo'), ('Le subjonctif présent', '虚拟式现在时', 'B1', 'cur'),
        ('Subjonctif après les conjonctions', '连词后的虚拟式', 'B2', 'todo'), ('Subjonctif ou indicatif ?', '虚拟式还是直陈式', 'B2', 'todo'), ('L’impératif', '命令式', 'A2', 'done')]
sl = ''.join(f'<div class="kp2{" cur" if s == "cur" else ""}"><div><b class="fr-t">{a}</b><small class="zh-t">{b}</small></div>{lv(l, l == MY)}{hb("var(--orange)") if s == "cur" else ""}</div>' for a, b, l, s in same)
pre = ''.join(f'<div class="kp2"><div><b class="fr-t">{a}</b><small class="zh-t">{b}</small></div>{lv(l)}<span class="st done">已学</span></div>' for a, b, l in [('Le présent', '现在时', 'A1'), ('L’impératif', '命令式', 'A2')])
lesson = page('系统学习 · 知识点', f'''
<div class="band" style="padding-bottom:20px">{nav()}<div class="head"><div><span class="k">Apprendre › Grammaire › Les modes</span>
<div style="display:flex;align-items:center;gap:18px"><h1 style="font-size:46px">Le subjonctif présent</h1>{lv('B1', True)}</div><div class="zh">虚拟式现在时 · 语法 · 语式第 3 个知识点 · 约 15 分钟</div></div>
<div class="r"><div class="d">3 / 5</div><small>本节进度</small></div></div></div>
<div class="wall"><div class="gl">
<article class="card les">{hb()}
<div class="tabs2">{''.join(f'<a class="{"on" if i == 2 else ""}">{t}</a>' for i, t in enumerate(['1 什么时候用', '2 怎么变位', '3 例句', '4 常见错误', '5 配套练习']))}</div>
<h3 class="zh-t" style="color:var(--navy);font-size:20px;margin:18px 0 6px">例句：听一听，跟读</h3><p class="sub">虚拟式用在表示愿望、情感、必要和怀疑的从句里，从句由 que 引出。</p>
{''.join(f'<div class="exs"><span class="pl">{ic("play",12)}</span><div><p class="fr-t">{f}</p><small class="zh-t">{z}</small></div><span class="tg2">{t}</span></div>' for f, z, t in [
    ('Il faut que tu <b>prennes</b> le train de huit heures.', '你得坐八点的火车。', '必要'),
    ('Je veux que vous <b>soyez</b> à l’heure.', '我希望你们准时。', '愿望'),
    ('Elle est contente que nous <b>venions</b> dîner.', '我们来吃晚饭，她很高兴。', '情感'),
    ('Je doute qu’il <b>sache</b> la réponse.', '我怀疑他知道答案。', '怀疑')])}
<div class="nx"><a class="chipb">{ic('chevl',12)} 2 怎么变位{hb()}</a><a class="chipb on" style="margin-left:auto">4 常见错误 {ic('arrow',12)}</a></div></article>
<aside class="sd">
<div class="card">{hb()}<span class="lab" style="--lc:var(--green)">Avant · 先学过这些更容易</span>{pre}</div>
<div class="card">{hb()}<span class="lab" style="--lc:var(--orange)">Dans ce chapitre · 同章知识点</span><p class="sub" style="margin:4px 0 6px">语式 · 6 个知识点，难度从 A2 到 B2</p>{sl}</div>
<div class="card">{hb()}<span class="lab" style="--lc:var(--plum)">Voir aussi · 相关</span>
<div class="kp2"><div><b class="fr-t">prendre · subjonctif</b><small class="zh-t">动词变位 › prendre</small></div>{lv('B1', True)}</div>
<div class="kp2"><div><b class="fr-t">Expression de la volonté</b><small class="zh-t">词汇 › 情感与人际</small></div>{lv('B1', True)}</div></div>
</aside></div></div>''', XCSS + '''
.band h1{margin:2px 0}
.gl{display:grid;grid-template-columns:1fr 380px;gap:22px;align-items:start}
.les{padding:26px 36px}
.tabs2{display:flex;gap:26px;border-bottom:1px dashed var(--rule)}
.tabs2 a{font-family:var(--zh);font-size:15px;color:var(--soft);padding-bottom:10px;position:relative}
.tabs2 a.on{color:var(--navy)}.tabs2 a.on:after{content:'';position:absolute;left:0;right:0;bottom:-2px;height:3px;border-radius:3px;background:var(--orange);filter:url(#wob)}
.exs{display:flex;gap:16px;align-items:center;padding:16px 0;border-bottom:1px dashed var(--rule)}
.exs .pl{width:34px;height:34px;border-radius:50%;background:var(--navy);color:var(--cream);display:grid;place-items:center;flex-shrink:0}
.exs p{font-size:20px;line-height:1.5}.exs p b{color:var(--green);border-bottom:2.5px solid var(--orange);font-weight:400}.exs small{font-size:14px}
.exs .tg2{margin-left:auto;font-family:var(--zh);font-size:12.5px;color:var(--ink2);background:var(--cream);border-radius:20px;padding:3px 12px}
.nx{display:flex;margin-top:22px}
.sd{display:flex;flex-direction:column;gap:20px}
.kp2{position:relative;display:flex;align-items:center;gap:10px;padding:9px 10px;border-radius:12px}
.kp2>div{flex:1}.kp2 b{display:block;font-weight:400;font-size:15px}.kp2 small{font-size:12.5px}
.kp2.cur{background:#fdf1e6}''')

PAGES = {'l4-learn-conjugation': conj, 'l5-learn-phonetics': phon, 'l6-learn-lesson': lesson}
