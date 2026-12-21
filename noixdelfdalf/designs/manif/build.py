import os
S=os.path.dirname(os.path.abspath(__file__))
N=os.path.join(os.path.dirname(S),'fonts','node_modules')
css=[f"{N}/lxgw-wenkai-webfont/lxgwwenkai-regular.css"]+[f"{N}/@fontsource/nunito/{w}.css" for w in (400,600,700,800)]
links=''.join(f'<link rel="stylesheet" href="file://{c}">' for c in css)

def P(fr,zh): return f'<p class="fr">{fr}</p><p class="zh">{zh}</p>'
def H(n,fr,zh): return f'<h2 class="sec"><span class="num hand">{n}</span><span class="hand">{fr}</span><span class="zh-h">{zh}</span></h2>'

# ---------- 头图：标语牌 + 巴黎屋顶 ----------
def sign(x,y,w,h,rot,fill,lines,ink='#262a3d',fs=22):
    t=''.join(f'<text x="{w/2}" y="{h/2+(i-(len(lines)-1)/2)*fs*1.15+fs*.35}" text-anchor="middle" font-size="{fs}" fill="{ink}" class="hs">{l}</text>' for i,l in enumerate(lines))
    return f'''<g transform="translate({x} {y}) rotate({rot} {w/2} {h})"><rect x="{w/2-4}" y="{h-6}" width="8" height="120" rx="3" fill="#b98a5e" stroke="#262a3d" stroke-width="2.5"/>
<rect width="{w}" height="{h}" rx="6" fill="{fill}" stroke="#262a3d" stroke-width="3"/>{t}</g>'''
roofs='M0 250 L0 196 L40 196 L40 176 L58 176 L58 196 L96 196 L110 170 L170 170 L184 196 L230 196 L230 160 L246 160 L246 150 L258 150 L258 160 L300 160 L300 200 L350 200 L362 178 L430 178 L442 200 L520 200 L520 168 L534 168 L534 156 L546 156 L546 168 L600 168 L600 190 L660 190 L672 166 L740 166 L752 190 L820 190 L820 172 L836 172 L836 160 L848 160 L848 172 L900 172 L900 250 Z'
crowd=''.join(f'<g transform="translate({x} {y})"><path d="M-26 60 Q-26 20 0 20 Q26 20 26 60 Z" fill="{c}" stroke="#262a3d" stroke-width="2.5"/><circle cy="6" r="15" fill="{s}" stroke="#262a3d" stroke-width="2.5"/></g>'
  for x,y,c,s in [(40,300,'#3c6797','#f1c9a5'),(100,292,'#d9552c','#e0b089'),(160,304,'#2f7a4e','#f6d3b5'),(222,290,'#f2c14e','#c98f5b'),(284,302,'#72557e','#f1c9a5'),(346,292,'#3c6797','#e8bc96'),(410,304,'#c4543f','#f6d3b5'),(470,292,'#2f7a4e','#d9a67c'),(532,302,'#f3c6a8','#f1c9a5'),(594,290,'#262a3d','#e0b089'),(656,304,'#d9552c','#f6d3b5'),(718,292,'#3c6797','#c98f5b'),(780,302,'#f2c14e','#f1c9a5'),(842,292,'#72557e','#e8bc96'),(70,330,'#c4543f','#f6d3b5'),(190,334,'#3c6797','#e0b089'),(316,332,'#f2c14e','#f1c9a5'),(440,334,'#2f7a4e','#c98f5b'),(564,332,'#d9552c','#f6d3b5'),(688,334,'#72557e','#e0b089'),(812,332,'#2f7a4e','#f1c9a5')])
signs=(sign(60,70,190,92,-6,'#fffdf8',['VIE CHÈRE :','ÇA SUFFIT !'],'#d9552c',26)+sign(300,40,210,96,4,'#f2c14e',['Nos salaires,','pas vos économies'],fs=21)
 +sign(560,78,170,86,-3,'#dcede5',['Le plein','ou le frigo ?'],'#2f7a4e',23)+sign(748,52,130,80,7,'#f6dcd6',['Services','publics !'],'#c4543f',22))
HERO=f'''<svg viewBox="0 0 900 380" class="hero-art" role="img" aria-label="插画：举着标语牌的游行人群，背景是巴黎屋顶">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7d7bf"/><stop offset="1" stop-color="#fbeee2"/></linearGradient></defs>
<rect width="900" height="380" fill="url(#sky)"/>
<circle cx="760" cy="86" r="40" fill="#fbe3c9"/>
<g transform="translate(700 70)" opacity=".55"><path d="M30 0 L33 0 L36 40 L46 110 L54 110 L58 130 L2 130 L6 110 L14 110 L24 40 Z" fill="#b8c7bf" stroke="#8fa59a" stroke-width="2"/></g>
<path d="{roofs}" fill="#c9e2d6" stroke="#8fb5a3" stroke-width="2.5" transform="translate(0 30)"/>
{signs}{crowd}
<rect width="900" height="380" fill="none" stroke="#262a3d" stroke-width="0"/>
</svg>'''

# ---------- 实拍图 / 视频 ----------
import json
MEDIA=json.load(open(os.path.join(S,'media.json'))) if os.path.exists(os.path.join(S,'media.json')) else {}
CAM='<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 7h3l2-2h6l2 2h3v12H4z"/><circle cx="12" cy="13" r="4"/></svg>'
def img(k,h):
    m=MEDIA.get(k,{})
    if m.get('file'): return f'<img src="file://{S}/media/{m["file"]}" style="height:{h}px;object-position:{m.get("pos","center")}" alt="">'
    return f'<div class="ph" style="height:{h}px">{CAM}<span>实拍图位置</span></div>'
def PHOTO(k,cap,h=420,tag=None):
    m=MEDIA.get(k,{})
    t=f'<span class="ptag">{tag or m.get("tag")}</span>' if (tag or m.get('tag')) else ''
    return f'<figure class="photo">{img(k,h)}{t}<span class="credit">{m.get("credit","摄影：— · 来源：—")}</span><figcaption>{cap}</figcaption></figure>'
def VIDEO(k,title,src,dur,h=300):
    return f'''<figure class="video"><div class="vbox">{img(k,h)}<span class="play"><svg width="30" height="30" viewBox="0 0 24 24"><path d="M8 5v14l11-7z" fill="#fff"/></svg></span>{f'<span class="dur">{dur}</span>' if dur else ''}<span class="vsrc">{src}</span></div>
<figcaption><b>视频 · {title}</b><span>来源：{src} · 点击后在本页播放，可开法语字幕；频道名待核实</span></figcaption></figure>'''

# ---------- 议会示意 ----------
import math,random
random.seed(4)
seats=''
rows=[(150,22),(176,26),(202,30),(228,34),(254,38),(280,42)]
groups=[(0,.13,'#c4543f'),(.13,.30,'#e98a7a'),(.30,.38,'#7fb89a'),(.38,.62,'#f2c14e'),(.62,.75,'#6f9bd1'),(.75,1,'#3a4a74')]
for rad,n in rows:
    for i in range(n):
        f=i/(n-1);a=math.pi*(1-f)
        x=330+rad*math.cos(a);y=300-rad*math.sin(a)
        col=[c for lo,hi,c in groups if lo<=f<=hi][0]
        seats+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.2" fill="{col}" stroke="#262a3d" stroke-width="1.4"/>'
HEMI=f'''<figure class="hemi"><svg viewBox="0 0 660 320" role="img" aria-label="国民议会示意图" overflow="visible">{seats}
<rect x="270" y="262" width="120" height="38" rx="8" fill="#fffdf8" stroke="#262a3d" stroke-width="2.5"/><text x="330" y="287" text-anchor="middle" font-size="17" class="hs" fill="#262a3d">Gouvernement</text>
<g transform="translate(596 62) rotate(-12)"><circle r="54" fill="none" stroke="#d9552c" stroke-width="5"/><circle r="44" fill="none" stroke="#d9552c" stroke-width="2"/><text y="-4" text-anchor="middle" font-size="30" fill="#d9552c" class="hs">49.3</text><text y="20" text-anchor="middle" font-size="12" fill="#d9552c" class="hs">sans vote</text></g>
</svg><figcaption><b>示意图</b>国民议会里没有任何一方过半数（颜色代表不同党团，席位数仅作示意），政府只能动用 49.3 让预算通过。</figcaption></figure>'''

# ---------- 两种节奏 ----------
RHYTHM='''<div class="rhythm">
<div class="rh sat"><div class="rh-cal"><span>L</span><span>M</span><span>M</span><span>J</span><span>V</span><b>S</b><span>D</span></div>
<p class="hand rh-t">Le samedi</p><p class="rh-zh">周六 · 街头</p>
<ul><li>公民团体（包括“黄马甲”的协调组织）</li><li>高中生、大学生</li><li>10 月 17 日起，每个周六都有游行</li></ul></div>
<div class="rh wk"><div class="rh-cal"><span>L</span><b>M</b><span>M</span><b>J</b><span>V</span><span>S</span><span>D</span></div>
<p class="hand rh-t">En semaine</p><p class="rh-zh">工作日 · 罢工</p>
<ul><li>联合工会：CFDT、CGT、FO、Unsa、FSU</li><li>公务员工会</li><li>11 月 5 日、11 月 17 日、12 月 1 日</li></ul></div>
<div class="rh-mid"><span class="hand">vie chère</span><small>同一个口号</small></div>
</div>'''

# ---------- 时间线 ----------
TL=[
 ('17 sept.','gov','Lecornu présente les grandes lignes du budget 2027 : environ 54 milliards d’euros d’économies.','勒科尔尼公布 2027 年预算大方向：节支约 540 亿欧元，退休人员和住房补助在列。'),
 ('29 sept.','gr','Les syndicats de la fonction publique manifestent contre le gel du point d’indice.','公务员工会上街，反对继续冻结工资指数点。'),
 ('début oct.','rue','L’expression « vie chère » s’impose dans le débat national.','“生活太贵”成为全国舆论的关键词。'),
 ('sam. 17 oct.','rue','Première grande journée : 550 000 manifestants selon l’Intérieur, 800 000 selon les organisateurs. Violences dans plusieurs villes.','第一个大日子：内政部统计 55 万人，组织方称 80 万；多个城市发生冲突。'),
 ('jeu. 5 nov.','gr','Grève intersyndicale : 575 000 manifestants (Intérieur), près de 1,6 million (CGT).','联合工会大罢工：内政部 57.5 万，CGT 称近 160 万。'),
 ('ven. 13 nov.','gov','Lecornu reçoit les syndicats de fonctionnaires et ouvre un mois de discussions sur les bas salaires.','总理接见公务员工会，开启为期一个月的低工资谈判，约定 12 月 11 日再谈。'),
 ('mar. 17 nov.','gr','Grève dans la fonction publique : 146 000 (Intérieur), plus de 500 000 (CGT).','公务员罢工：内政部 14.6 万，CGT 称 50 万以上。'),
 ('sam. 28 nov.','rue','44 500 manifestants : le mouvement s’essouffle.','4.45 万人上街，势头明显减弱。'),
 ('mar. 1er déc.','gr','48 000 manifestants (Intérieur), 100 000 (CGT). Moins de 2 % de grévistes dans la fonction publique d’État.','内政部 4.8 万，CGT 称 10 万；国家公务员罢工率不到 2%。'),
 ('mer. 16 déc.','gov','Le budget est adopté en nouvelle lecture à l’Assemblée, grâce au 49.3.','预算靠宪法 49.3 条在国民议会二读通过。'),
 ('ven. 18 déc.','gov','Adoption définitive du budget 2027 : les dernières motions de censure sont rejetées.','2027 年预算最终通过，最后的不信任动议被否决。'),
 ('sam. 19 déc.','rue','73 000 manifestants selon l’Intérieur, dont 5 500 à Paris. Heurts le soir aux Halles.','内政部统计 7.3 万人，其中巴黎 5500 人；晚上在 Les Halles 发生冲突。'),
]
TLH='<ol class="tl">'+''.join(f'<li class="{k}"><span class="tl-d hand">{d}</span><span class="tl-dot"></span><div><p class="fr">{fr}</p><p class="zh">{zh}</p></div></li>' for d,k,fr,zh in TL)+'</ol>'
LEG='<div class="legend"><span class="rue">街头游行（多为周六）</span><span class="gr">工会罢工（工作日）</span><span class="gov">政府与议会</span></div>'

# ---------- 人数图 ----------
DATA=[('17 oct.','sam.',550,800),('5 nov.','jeu.',575,1600),('17 nov.','mar.',146,500),('28 nov.','sam.',44.5,None),('1er déc.','mar.',48,100),('19 déc.','sam.',73,None)]
W=760;L=110;MAX=1600;sc=(W-L-140)/MAX
rows=''
for i,(d,j,a,b) in enumerate(DATA):
    y=20+i*58
    rows+=f'<text x="0" y="{y+16}" class="cd hs" font-size="19">{d}</text><text x="0" y="{y+36}" font-size="12.5" fill="#7a7d8a" class="cn">{j}</text>'
    if b: rows+=f'<rect x="{L}" y="{y}" width="{b*sc:.1f}" height="20" rx="5" fill="#fbe3d6" stroke="#d9552c" stroke-width="1.6" stroke-dasharray="5 4"/><text x="{L+b*sc+8:.1f}" y="{y+15}" font-size="13" fill="#d9552c" class="cn">{b:g} k · 组织方</text>'
    rows+=f'<rect x="{L}" y="{y+24}" width="{a*sc:.1f}" height="20" rx="5" fill="#d9552c"/><text x="{L+a*sc+8:.1f}" y="{y+39}" font-size="13.5" fill="#262a3d" font-weight="700" class="cn">{a:g} k · 内政部</text>'
CHART=f'<svg viewBox="0 0 {W} {20+len(DATA)*58}" class="chart" role="img" aria-label="各次游行人数：内政部与组织方统计对比">{rows}</svg>'

# ---------- 预算卡片 ----------
CARDS=[('Abattement des retraités','退休人员 10% 税收减免','<s>4 439 €</s> → 1 000 €','每户减免上限大幅降低；2025 年不用交税的退休家庭有一年过渡期','orange'),
 ('Pensions de base','基本养老金','+1,8 %','1 月 1 日照常随物价上调，富裕退休人员也一样','green'),
 ('APL · prime d’activité','住房补助 · 就业补贴','gel','2027 年冻结，不再随物价上调','blue'),
 ('Point d’indice','公务员工资指数点','gel','继续冻结；政府改为讨论提高最低几档工资','red'),
 ('Déficit public','公共赤字目标','5 % du PIB','2026 年为 5.4%，2027 年目标降到 5%','ink')]
CARDH='<div class="bcards">'+''.join(f'<div class="bc {c}"><p class="hand bc-fr">{fr}</p><p class="bc-zh">{zh}</p><p class="bc-big hand">{big}</p><p class="bc-note">{n}</p></div>' for fr,zh,big,n,c in CARDS)+'</div>'

VOC=[('la vie chère','生活成本高、物价贵'),('une manifestation','游行示威'),('faire grève','罢工'),('l’intersyndicale','工会联盟（多个工会联合）'),('le pouvoir d’achat','购买力'),('le point d’indice','公务员工资指数点'),('geler','冻结（gel 冻结）'),('un abattement','（税收）减免额'),('une motion de censure','不信任动议'),('s’essouffler','（运动）势头减弱')]
SRC=['franceinfo · 11–12 月多篇直播与解读','Ouest-France · 10 月 17 日、11 月 5 日、12 月 16 日','ICI（France Bleu）· 11 月 5 日','France 24 / AFP · 9 月 17 日','Outre-mer La 1ère · 关于“vie chère”的由来','RTS、La Libre · 12 月 19 日','Moneyvox · 2027 年预算条款']

html=f'''<!doctype html><html lang="zh"><meta charset="utf-8">{links}<style>
@font-face{{font-family:Journal;src:url(file://{S}/Journal.ttf);font-weight:700}}
:root{{--peach:#f3c6a8;--mint:#dcede5;--mint-line:#c9e2d6;--paper:#fffdf8;--ink:#262a3d;--soft:#4a4e60;--muted:#7a7d8a;--green:#2f7a4e;--orange:#d9552c;--blue:#3c6797;--red:#c4543f}}
*{{box-sizing:border-box}}body{{margin:0;width:1440px;font-family:Nunito,'LXGW WenKai',sans-serif;color:var(--ink);background:var(--mint);line-height:1.6;-webkit-font-smoothing:antialiased}}
p,h1,h2,h3{{margin:0}}.hand,.hs{{font-family:Journal,'LXGW WenKai';font-weight:700}}.cn{{font-family:Nunito,'LXGW WenKai'}}
.wrap{{padding:0 64px}}
header{{background:var(--peach);display:flex;align-items:center;gap:24px;padding:14px 64px 6px}}
.brand{{display:flex;align-items:center;gap:12px}}.brand img{{width:50px}}.brand b{{display:block;font-family:'LXGW WenKai';font-weight:400;font-size:24px;color:#684633;line-height:1.2}}.brand small{{font-size:14px;color:var(--orange)}}
nav{{display:flex;gap:26px;margin-left:16px;flex:1}}nav a{{font-family:'LXGW WenKai';font-size:17px;padding:8px 0 6px;border-bottom:3px solid transparent;display:flex;gap:8px;align-items:baseline}}nav a small{{font-family:Journal;font-weight:700;font-size:13px;opacity:.78}}nav a.on{{border-color:var(--orange)}}nav a.on small{{color:var(--orange);opacity:1}}
.search{{border:2px solid var(--ink);border-radius:999px;background:var(--paper);padding:8px 16px;width:210px;color:var(--muted);font-family:'LXGW WenKai';font-size:15px}}
.av{{width:50px;height:50px;border-radius:50%;border:2.5px solid var(--ink);background:#fbefcf;display:grid;place-items:center;font-size:20px}}
.hero{{background:var(--peach);padding:6px 64px 16px;display:flex;justify-content:space-between;align-items:flex-end}}
.kick{{color:var(--orange);font-size:20px}}.kick span{{font-family:'LXGW WenKai';font-weight:400;font-size:19px}}
.hero h1{{font-family:Journal;color:var(--green);font-size:50px;line-height:1.13;margin-top:4px}}
.hero .sub{{font-family:'LXGW WenKai';font-size:19px;letter-spacing:.05em;margin-top:6px}}
.meta{{font-family:'LXGW WenKai';font-size:16px;letter-spacing:.05em;text-align:right}}
.grid{{background-color:var(--mint);background-image:linear-gradient(var(--mint-line) 1.5px,transparent 1.5px),linear-gradient(90deg,var(--mint-line) 1.5px,transparent 1.5px);background-size:68px 52px;padding:24px 0 40px}}
.cols{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,980px) minmax(0,1fr);gap:0 26px;align-items:start}}.cols>article{{grid-column:2}}
.card{{background:var(--paper);border:2.5px solid var(--ink);border-radius:26px 30px 26px 23px;padding:28px 34px}}
.side .card{{border:0;border-radius:22px;box-shadow:0 6px 20px #2f4a3d14;padding:22px 24px}}
.tools{{display:flex;gap:10px;margin-bottom:18px}}.tools span{{border:2px solid var(--ink);border-radius:999px;padding:5px 15px;font-size:14px;font-weight:700}}.tools .dark{{background:var(--ink);color:#fff}}.tools .sp{{flex:1;border:0}}
.frame{{border:3px solid var(--orange);border-radius:18px;padding:6px;box-shadow:inset 0 0 0 5px #fff6ee}}.hero-art{{display:block;width:100%;border-radius:12px}}
.cap{{font-size:12.5px;color:var(--muted);margin:6px 2px 18px;font-family:'LXGW WenKai'}}
.lead .fr{{font-size:21px;line-height:1.6;font-weight:600}}.lead .zh{{font-size:16.5px}}
.fr{{font-size:17.5px;line-height:1.75}}.zh{{font-family:'LXGW WenKai';font-size:15.5px;line-height:1.8;color:var(--soft);margin:4px 0 16px}}
mark{{background:#fde3b8;border-radius:4px;padding:0 3px}}
.bref{{background:#fbf2e3;border-radius:18px;padding:18px 22px;margin:20px 0 8px;display:grid;grid-template-columns:repeat(2,1fr);gap:12px 24px}}
.bref h3{{grid-column:1/-1;font-family:Journal;color:var(--orange);font-size:21px}}.bref h3 span{{font-family:'LXGW WenKai';font-weight:400;font-size:18px}}
.bref div{{display:flex;gap:12px;font-family:'LXGW WenKai';font-size:15.5px;line-height:1.6}}.bref b{{flex:none;width:30px;height:30px;border-radius:50%;background:var(--orange);color:#fff;display:grid;place-items:center;font-family:Journal;font-size:15px}}
.bref i{{font-style:normal;color:var(--ink);font-weight:700}}
.sec{{display:flex;align-items:baseline;gap:12px;margin:34px 0 14px;padding-top:22px;border-top:2px dashed #e3ddd1}}
.sec .num{{color:#fff;background:var(--green);border-radius:50%;width:34px;height:34px;display:grid;place-items:center;font-size:18px;flex:none;align-self:center}}
.sec .hand{{font-size:28px;color:var(--green);font-weight:700}}.sec .num.hand{{color:#fff}}.zh-h{{font-family:'LXGW WenKai';font-size:20px;color:var(--soft)}}
.rhythm{{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:124px;margin:6px 0 18px}}
.rh{{border-radius:20px;padding:18px 20px}}.rh.sat{{background:#fbe6d6}}.rh.wk{{background:#e1eaf4}}
.rh-cal{{display:flex;gap:6px;margin-bottom:10px}}.rh-cal>*{{width:30px;height:30px;border-radius:8px;display:grid;place-items:center;font-size:13px;background:#fffdf8;color:var(--muted);font-weight:700}}
.sat .rh-cal b{{background:var(--orange);color:#fff}}.wk .rh-cal b{{background:var(--blue);color:#fff}}
.rh-t{{font-size:25px}}.sat .rh-t{{color:var(--orange)}}.wk .rh-t{{color:var(--blue)}}.rh-zh{{font-family:'LXGW WenKai';font-size:15px;color:var(--soft)}}
.rh ul{{margin:8px 0 0;padding-left:1.1em;font-family:'LXGW WenKai';font-size:15px;line-height:1.75}}
.rh-mid{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:104px;height:104px;border-radius:50%;background:var(--paper);border:3px solid var(--ink);display:grid;place-items:center;align-content:center;text-align:center}}
.rh-mid .hand{{font-size:22px;color:var(--red);line-height:1}}.rh-mid small{{font-family:'LXGW WenKai';font-size:13px;color:var(--soft)}}
.legend{{display:flex;gap:18px;font-family:'LXGW WenKai';font-size:14px;margin:0 0 10px}}.legend span::before{{content:'';display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:6px;vertical-align:-1px}}
.legend .rue::before{{background:var(--orange)}}.legend .gr::before{{background:var(--blue)}}.legend .gov::before{{background:var(--green)}}
.tl{{list-style:none;margin:0;padding:0;position:relative}}
.tl::before{{content:'';position:absolute;left:131px;top:10px;bottom:10px;width:3px;background:#e3ddd1;border-radius:2px}}
.tl li{{display:grid;grid-template-columns:118px 28px minmax(0,1fr);gap:0 8px;padding:7px 0}}
.tl-d{{font-size:18px;text-align:right;padding-top:2px;line-height:1.3}}.tl li .fr{{font-size:16px;line-height:1.55}}.tl li .zh{{font-size:14.5px;margin:2px 0 4px}}
.tl-dot{{width:18px;height:18px;border-radius:50%;border:3px solid var(--paper);margin:5px 0 0 6px;position:relative;z-index:1;box-shadow:0 0 0 2px currentColor;background:currentColor}}
.tl .rue{{color:var(--orange)}}.tl .gr{{color:var(--blue)}}.tl .gov{{color:var(--green)}}.tl li div{{color:var(--ink)}}
.tl li.big .fr{{font-weight:700}}
.chartbox{{background:#fbf8f2;border-radius:18px;padding:20px 22px 12px;margin:4px 0 16px}}.chart{{width:100%;display:block}}
.chartbox .note{{font-family:'LXGW WenKai';font-size:13.5px;color:var(--muted);margin-top:4px}}
.bcards{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:6px 0 18px}}.bc:first-child{{grid-column:span 2}}.bc:first-child .bc-big{{font-size:38px}}
.bc{{border-radius:18px;padding:14px 14px 16px;display:flex;flex-direction:column;gap:2px}}
.bc.orange{{background:#fbe6d6}}.bc.green{{background:#e2f0e8}}.bc.blue{{background:#e1eaf4}}.bc.red{{background:#f8e1e1}}.bc.ink{{background:#ebe8f0}}
.bc-fr{{font-size:18px}}.bc.orange .bc-fr,.bc.orange .bc-big{{color:var(--orange)}}.bc.green .bc-fr,.bc.green .bc-big{{color:var(--green)}}.bc.blue .bc-fr,.bc.blue .bc-big{{color:var(--blue)}}.bc.red .bc-fr,.bc.red .bc-big{{color:var(--red)}}.bc.ink .bc-fr,.bc.ink .bc-big{{color:#4b2f4e}}
.bc-zh{{font-family:'LXGW WenKai';font-size:13.5px;color:var(--soft)}}.bc-big{{font-size:32px;margin:8px 0 4px;line-height:1.1}}.bc-big s{{font-size:24px;opacity:.55}}
.bc-note{{font-family:'LXGW WenKai';font-size:13px;line-height:1.55;color:var(--soft)}}
.hemi{{margin:0 0 8px;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:20px;align-items:center;background:#fbf8f2;border-radius:18px;padding:16px 22px}}.hemi svg{{width:100%}}.hemi figcaption{{font-family:'LXGW WenKai';font-size:14.5px;line-height:1.75;color:var(--soft)}}.hemi figcaption b{{display:block;color:var(--ink);font-size:16px}}
.quote{{border-left:4px solid var(--orange);padding:4px 0 4px 18px;margin:6px 0 18px}}.quote .fr{{font-size:20px;font-weight:600;color:#4b2f4e}}
.end{{display:flex;justify-content:space-between;align-items:center;margin-top:26px;padding-top:18px;border-top:2px dashed #e3ddd1;font-family:'LXGW WenKai';font-size:14px;color:var(--muted)}}

.rail{{grid-column:3;justify-self:start;position:sticky;top:20px;display:grid;gap:8px;justify-items:center;background:var(--paper);border-radius:22px;padding:14px 8px;box-shadow:0 6px 20px #2f4a3d1c;width:84px}}
.rail-h{{font-size:15px;color:var(--muted)}}
.rb{{all:unset;cursor:pointer;display:grid;justify-items:center;gap:4px;width:68px;padding:10px 0 8px;border-radius:16px;color:var(--soft);position:relative}}
.rb span{{font-family:'LXGW WenKai';font-size:13px;line-height:1.2;text-align:center}}
.rb b{{position:absolute;top:4px;right:6px;min-width:18px;height:18px;border-radius:9px;background:var(--orange);color:#fff;font-size:11px;display:grid;place-items:center;padding:0 4px}}
.rb:hover{{background:#f6efe3}}.rb.on{{background:var(--ink);color:#fff}}.rb.on b{{background:#f7c08f;color:var(--ink)}}
.rail-tip{{font-family:'LXGW WenKai';font-size:11.5px;color:var(--muted);text-align:center;line-height:1.4;border-top:1.5px dashed #e3ddd1;padding-top:8px}}
.drawer{{position:fixed;top:0;right:0;bottom:0;width:400px;background:var(--paper);border-left:2.5px solid var(--ink);box-shadow:-20px 0 50px #262a3d2e;z-index:30;padding:20px 26px;overflow:auto;transform:translateX(105%);transition:transform .25s}}
body.dr-open .drawer{{transform:none}}body.dr-open .rail{{visibility:hidden}}
.dr-head{{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:18px}}
.dr-tabs{{display:flex;gap:4px;background:#f3eee4;border-radius:999px;padding:4px}}.dr-tabs button{{all:unset;cursor:pointer;font-family:'LXGW WenKai';font-size:14px;padding:5px 11px;border-radius:999px}}.dr-tabs button.on{{background:var(--ink);color:#fff}}
.dr-x{{all:unset;cursor:pointer;width:34px;height:34px;border-radius:50%;border:2px solid var(--ink);display:grid;place-items:center;font-size:14px}}
.drawer section{{display:none}}.drawer section.on{{display:block}}
.dr-note{{font-family:'LXGW WenKai';font-size:13px;color:var(--muted);margin:2px 0 6px}}
.drawer .voc li{{display:flex;justify-content:space-between;align-items:center}}.spk{{font-size:14px;opacity:.6}}
.dr-btn{{all:unset;cursor:pointer;display:block;text-align:center;margin-top:14px;border:2px solid var(--ink);border-radius:999px;padding:8px;font-weight:700;font-size:14px}}
.tipc{{background:#f6f9fd;border-radius:14px;padding:12px 14px;margin-top:10px}}.tipc b{{font-family:'LXGW WenKai';font-size:15.5px}}.tipc p{{font-family:'LXGW WenKai';font-size:14px;line-height:1.75;color:var(--soft);margin-top:4px}}
.w,.w-on{{border-bottom:2px dotted var(--orange);cursor:pointer;position:relative}}.w-on{{background:#fde3b8;border-radius:4px 4px 0 0}}
.tipdot{{display:inline-grid;place-items:center;width:18px;height:18px;border-radius:50%;background:var(--blue);color:#fff;font-size:11px;font-weight:800;vertical-align:super;margin-left:2px;cursor:pointer;position:relative}}
.pop{{position:absolute;z-index:20;width:330px;color:var(--ink);font-size:15px;font-weight:400;letter-spacing:0;text-transform:none;background:var(--paper);border:2.5px solid var(--ink);border-radius:18px;padding:14px 16px;box-shadow:0 18px 40px #262a3d33;font-family:Nunito,'LXGW WenKai';text-align:left;line-height:1.5;white-space:normal}}
.pop.r::before{{left:auto;right:18px}}.video .ph svg,.video .ph span{{display:none}}.pop::before{{content:'';position:absolute;top:-9px;left:28px;width:14px;height:14px;background:var(--paper);border-left:2.5px solid var(--ink);border-top:2.5px solid var(--ink);transform:rotate(45deg)}}
.pop .pk{{font-family:Journal;font-size:15px;color:var(--orange)}}.pop .pk.b{{color:var(--blue)}}.pop h4{{margin:2px 0;font-size:18px}}.pop .pz{{font-family:'LXGW WenKai';font-size:14.5px;color:var(--soft)}}
.pop .pe{{font-size:14px;font-style:normal;margin-top:6px;padding-top:6px;border-top:1.5px dashed #e3ddd1}}.pop .pa{{display:flex;gap:8px;margin-top:10px}}.pop .pa span{{border:2px solid var(--ink);border-radius:999px;padding:3px 12px;font-size:13px;font-weight:700}}.pop .pa span.pri{{background:var(--orange);border-color:var(--orange);color:#fff}}
.ask{{margin-top:26px;border:2px dashed #cfc8ba;border-radius:16px;padding:14px 18px}}.ask summary{{list-style:none;cursor:pointer;font-family:'LXGW WenKai';font-size:17px}}.ask summary .hand{{color:var(--green);font-size:20px}}.ask small{{float:right;color:var(--orange);font-size:14px}}
.photo,.video{{margin:6px 0 20px;position:relative}}
.photo img,.vbox img{{display:block;width:100%;object-fit:cover;border-radius:16px}}
.ph{{border-radius:16px;background:repeating-linear-gradient(135deg,#ece6da 0 12px,#e4ddd0 12px 24px);display:grid;place-items:center;align-content:center;gap:6px;color:#9a948a;font-family:'LXGW WenKai'}}
.ptag{{position:absolute;top:12px;left:12px;background:#262a3dcc;color:#fff;font-family:'LXGW WenKai';font-size:13px;border-radius:999px;padding:2px 10px}}
.credit{{position:absolute;right:10px;top:12px;background:#000a;color:#fff;font-size:11.5px;border-radius:6px;padding:2px 8px;max-width:60%;text-align:right}}
.photo figcaption,.video figcaption{{font-family:'LXGW WenKai';font-size:14px;color:var(--soft);line-height:1.65;margin-top:8px;display:grid}}
.photo figcaption b,.video figcaption b{{color:var(--ink);font-weight:700}}.video figcaption span{{font-size:12.5px;color:var(--muted)}}
.vbox{{position:relative;border-radius:16px;overflow:hidden}}.vbox::after{{content:'';position:absolute;inset:0;background:linear-gradient(transparent 55%,#0008)}}
.play{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:72px;height:72px;border-radius:50%;background:var(--orange);display:grid;place-items:center;z-index:2;box-shadow:0 8px 24px #0005;border:4px solid #fff}}
.dur{{position:absolute;right:12px;bottom:12px;z-index:2;color:#fff;background:#000a;border-radius:6px;padding:1px 8px;font-size:13px;font-weight:700}}
.vsrc{{position:absolute;left:14px;bottom:12px;z-index:2;color:#fff;font-size:13px;font-weight:700}}
.duo{{display:grid;grid-template-columns:1.25fr 1fr;gap:16px}}.duo .photo{{margin-bottom:6px}}

.sk{{font-family:Journal;font-size:20px}}.sk span{{font-family:'LXGW WenKai';font-weight:400;font-size:18px}}
.voc{{list-style:none;margin:8px 0 0;padding:0}}.voc li{{padding:7px 0;border-bottom:1.5px dashed #e3ddd1}}.voc li:last-child{{border:0}}.voc b{{display:block;font-weight:600;font-size:15.5px}}.voc small{{font-family:'LXGW WenKai';font-size:13.5px;color:var(--soft)}}
.tip p{{font-family:'LXGW WenKai';font-size:14.5px;line-height:1.75;color:var(--soft);margin-top:6px}}.tip b{{color:var(--ink)}}
.srcl{{margin:8px 0 0;padding-left:1.1em;font-family:'LXGW WenKai';font-size:13.5px;line-height:1.75;color:var(--soft)}}
.q{{font-family:'LXGW WenKai';font-size:15px;line-height:1.7;margin-top:6px}}.q .fr{{font-size:15.5px;line-height:1.6}}
.ans{{margin-top:10px;border:2px dashed #cfc8ba;border-radius:12px;padding:10px;color:var(--muted);font-size:13.5px}}
footer{{background:#2e2b38;color:#d9d6e0;padding:22px 64px;display:flex;gap:28px;font-family:'LXGW WenKai';font-size:14px}}footer .hand{{color:#f7c08f;font-size:19px}}
</style>
<header><div class="brand"><img src="file://{S}/logo.png"><div><b>胡桃法语</b><small class="hand">Maison Noix</small></div></div>
<nav><a>首页<small>Accueil</small></a><a class="on">法国新闻<small>Actualités</small></a><a>系统学习<small>Apprendre</small></a><a>题库练习<small>S’exercer</small></a><a>找老师<small>Professeurs</small></a></nav>
<span class="search">搜索语法、词汇、文章</span><span class="av hand">N</span></header>
<section class="hero"><div><p class="hand kick">Récit · <span>长文</span></p><h1>Vie chère : trois mois de colère</h1><p class="sub">“生活太贵了”：法国街头的三个月</p></div>
<p class="meta">21 déc. · B2 · 12 分钟 · 社会</p></section>
<main class="grid"><div class="wrap cols">
<article class="card">
<div class="tools"><span>← 法国新闻</span><span class="sp"></span><span class="dark">中法对照</span><span>▶ 朗读全文</span><span>☆ 收藏</span></div>
<div class="frame">{HERO}</div><p class="cap">插画：编辑部绘制，标语为游行中常见的口号，仅作示意</p>
<div class="lead">{P('Depuis la mi-octobre, la France vit au rythme des manifestations contre la « vie chère ». Le samedi, des collectifs citoyens et des lycéens ; en semaine, les syndicats. Le 18 décembre, le gouvernement a pourtant fait adopter son budget 2027. Retour sur un mouvement, de ses causes à ses suites.','从十月中旬起，法国一直处在反“生活太贵”的游行节奏里：周六是公民团体和高中生，工作日是工会罢工。12 月 18 日，政府还是让 2027 年预算通过了。这篇文章从起因讲到后续，带你看懂这场运动。')}</div>
<div class="bref"><h3>En bref · <span>一分钟看懂</span></h3>
<div><b>1</b><span><i>起因：</i>油价和日常开销上涨，工资跟不上；政府的 2027 年预算又要省下约 540 亿欧元。</span></div>
<div><b>2</b><span><i>谁上街：</i>周六是公民团体和学生，工作日是 CGT、CFDT 等工会联合罢工。</span></div>
<div><b>3</b><span><i>规模：</i>10 月 17 日最多，内政部统计 55 万人；12 月 19 日降到约 7.3 万人。</span></div>
<div><b>4</b><span><i>结果：</i>预算靠宪法 49.3 条于 12 月 18 日通过：冻结住房补助，收紧退休人员税收减免。</span></div></div>

{H(1,'Pourquoi maintenant ?','为什么是现在？')}
{P('Tout commence avec une sensation partagée : tout coûte plus cher. Le carburant, les courses, le loyer… et des salaires qui ne suivent pas. À partir du début du mois d’octobre, syndicats, médias et responsables politiques reprennent la même expression : la « lutte contre la <span class=w>vie chère</span> ». Le mot n’est pas nouveau : en Outre-mer, il désigne depuis des décennies la colère contre des prix très élevés.','一切都始于一种普遍的感受：什么都变贵了。油价、买菜、房租……工资却没有跟上。从 10 月初开始，工会、媒体和政界人士都用上了同一个说法：“反生活太贵”。这个词并不新：在法国海外省，它几十年来一直用来形容人们对高物价的不满。')}
{P('Au même moment, le gouvernement de Sébastien Lecornu prépare le budget 2027. Le 17 septembre, il annonce un effort d’environ 54 milliards d’euros. Les retraités sont mis à contribution, et les aides au logement (APL) ne seront pas revalorisées en 2027. Pour beaucoup, c’est <span class=w-on id=w-goutte>la goutte d’eau qui fait déborder le vase</span>.','与此同时，塞巴斯蒂安·勒科尔尼政府正在准备 2027 年预算。9 月 17 日，他宣布要节省约 540 亿欧元：退休人员要多出一份力，住房补助（APL）2027 年不再随物价上调。对很多人来说，这成了“压垮骆驼的最后一根稻草”。')}

{PHOTO('p1','<b>街头的游行队伍</b>反“生活太贵”的游行从 10 月中旬开始，周六的队伍里有“黄马甲”、学生和许多第一次上街的人。',440)}
{H(2,'Deux rythmes, un même mot d’ordre','两种节奏，同一个口号')}
{RHYTHM}
{P('Le mouvement avance sur deux jambes. Le samedi, des collectifs citoyens, dont la coordination des « gilets jaunes », descendent dans la rue avec des lycéens et des étudiants. En semaine, ce sont les syndicats qui appellent à la grève. Leurs revendications se ressemblent : de meilleurs salaires, des services publics qui fonctionnent et un budget moins dur pour les ménages modestes.','这场运动靠“两条腿”走路。周六上街的是公民团体（包括“黄马甲”的协调组织），还有高中生和大学生；工作日则由工会号召罢工。他们的诉求大同小异：涨工资、保住正常运转的公共服务、让预算对普通家庭不那么严苛。')}

{H(3,'Chronologie','时间线：从九月到圣诞前')}
{LEG}{TLH}
{VIDEO('v1',MEDIA.get('v1',{}).get('title','10 月 17 日 · 全国大游行现场'),MEDIA.get('v1',{}).get('src','YouTube'),MEDIA.get('v1',{}).get('dur','—'))}

{H(4,'Combien étaient-ils ?','到底有多少人上街？')}
<div class="chartbox">{CHART}<p class="note">单位：千人（k）。实色为内政部统计，虚线框为组织方（CGT 或活动发起方）公布；11 月 28 日和 12 月 19 日没有找到组织方的全国数字。</p></div>
{P('Les chiffres varient toujours selon qui compte<span class=tipdot>?</span> : le ministère de l’Intérieur donne des estimations prudentes, les syndicats des chiffres beaucoup plus hauts. Mais les deux séries racontent la même histoire : après le pic d’octobre et de début novembre, la mobilisation a nettement baissé en décembre.','人数总是取决于谁来数：内政部的估计偏保守，工会的数字高得多。但两组数字讲的是同一个故事：经过 10 月和 11 月初的高峰后，12 月的人数明显下降。')}

{H(5,'La réponse du gouvernement','政府怎么回应')}
{P('Le 13 novembre, Sébastien Lecornu reçoit les syndicats de fonctionnaires à Matignon. Il ouvre une discussion d’un mois, notamment sur la revalorisation des bas salaires, avec un nouveau rendez-vous fixé au 11 décembre. Mais le gouvernement refuse de dégeler le point d’indice, la principale demande des syndicats.','11 月 13 日，勒科尔尼在总理府接见公务员工会，开启为期一个月的讨论，重点是提高低工资，并约定 12 月 11 日再谈。但政府拒绝解冻工资指数点——这正是工会最主要的诉求。')}
{P('Côté budget, le gouvernement n’a pas de majorité à l’Assemblée nationale. Il utilise donc l’article 49.3<span class=tipdot id=t-493>?</span> de la Constitution, qui permet d’adopter un texte sans vote, sauf si une <span class=w>motion de censure</span> renverse le gouvernement. Toutes les motions sont rejetées : le budget 2027 est définitivement adopté le vendredi 18 décembre.','预算方面，政府在国民议会没有多数，于是动用宪法第 49.3 条：法案可以不经表决就通过，除非议会用不信任动议推翻政府。所有不信任动议都被否决，2027 年预算于 12 月 18 日（周五）最终通过。')}

{HEMI}
<div class="duo">{PHOTO('p2','<b>国民议会半圆形会场</b>577 名议员在这里辩论预算。今年没有任何一方占多数。',260)}{PHOTO('p3','<b>波旁宫</b>国民议会所在地，位于塞纳河左岸。',260)}</div>
{H(6,'Ce qui change en 2027','2027 年会变的几件事')}
{CARDH}
{P('Le recul le plus commenté concerne l’abattement fiscal de 10 % des retraités : son plafond passe de 4 439 euros à 1 000 euros par foyer. Le gouvernement proposait 3 000 euros ; c’est le plafond voté par le Sénat qui a été retenu.','最受关注的是退休人员 10% 的税收减免：每户上限从 4439 欧元降到 1000 欧元。政府原本提议 3000 欧元，最后采用的是参议院投票通过的上限。')}

{H(7,'Et maintenant ?','接下来呢？')}
{P('Le texte doit encore passer devant le Conseil constitutionnel. Dans la rue, le mouvement s’est essoufflé depuis octobre, mais la colère n’a pas disparu : les salaires et le pouvoir d’achat resteront au cœur du débat en 2027.','预算还要经过宪法委员会审查。街头的人数比十月少了很多，但不满并没有消失：工资和购买力仍会是 2027 年的核心话题。')}
{VIDEO('v2',MEDIA.get('v2',{}).get('title','12 月 19 日 · 圣诞前的最后一次大游行'),MEDIA.get('v2',{}).get('src','YouTube'),MEDIA.get('v2',{}).get('dur','—'),280)}
<details class="ask"><summary><span class="hand">À vous</span> · 读后一问 <small>点开作答</small></summary></details>
<div class="end"><span>编辑部综合整理 · 数字来自法国内政部和主流媒体 · 图片与视频来源见各自图注</span><span>上一篇 · 下一篇 ›</span></div>
</article>
<nav class="rail" aria-label="学习工具"><span class="rail-h hand">Outils</span>
<button data-tab="voc" class="rb"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 5h11a3 3 0 0 1 3 3v11H7a3 3 0 0 1-3-3z"/><path d="M8 9h6M8 13h4"/></svg><span>本文表达</span><b>10</b></button>
<button data-tab="tip" class="rb"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.6 1 2.5h6c0-.9.2-1.7 1-2.5A6 6 0 0 0 12 3z"/></svg><span>小知识</span><b>3</b></button>
<button data-tab="q" class="rb"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 5h16v11H9l-5 4z"/></svg><span>读后一问</span></button>
<button data-tab="src" class="rb"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg><span>来源</span><b>9</b></button>
<span class="rail-tip">点开看<br>不用就收起</span></nav>
</div></main>
<aside class="drawer" aria-label="学习工具面板"><div class="dr-head"><div class="dr-tabs"><button data-tab="voc">本文表达</button><button data-tab="tip">小知识</button><button data-tab="q">读后一问</button><button data-tab="src">来源</button></div><button class="dr-x" aria-label="收起">✕</button></div>
<section data-panel="voc"><p class="sk" style="color:var(--orange)">Vocabulaire · <span>本文表达</span></p><p class="dr-note">点文中带虚线的词，也能单独查看</p><ul class="voc">{''.join(f'<li><div><b>{a}</b><small>{b}</small></div><span class="spk">🔊</span></li>' for a,b in VOC)}</ul><button class="dr-btn">全部加入生词本</button></section>
<section data-panel="tip"><p class="sk" style="color:var(--blue)">Le saviez-vous ? · <span>小知识</span></p>
<div class="tipc"><b>49.3 是什么？</b><p>法国宪法第 49 条第 3 款：政府可以让一项法案不经国民议会表决直接通过。代价是议员可以提出不信任动议，如果过半数通过，政府就要下台。</p></div>
<div class="tipc"><b>为什么有两个人数？</b><p>内政部和组织方各数各的，方法和立场都不同，差两三倍很常见。媒体通常两个都报。</p></div>
<div class="tipc"><b>“vie chère” 从哪来？</b><p>这个说法在法国海外省用了几十年，指当地物价远高于本土。2026 年秋天被全国借用。</p></div></section>
<section data-panel="q"><p class="sk" style="color:var(--green)">À vous · <span>读后一问</span></p><div class="q"><p class="fr">Selon vous, pourquoi la mobilisation a-t-elle baissé en décembre ?</p><p>你觉得 12 月的人数为什么下降了？</p></div><div class="ans">用法语写两三句…</div><button class="dr-btn">提交，看参考思路</button></section>
<section data-panel="src"><p class="sk" style="color:#72557e">Sources · <span>来源</span></p><ul class="srcl">{''.join(f'<li>{x}</li>' for x in SRC)}</ul></section>
</aside>
<script>
const POPS={{'w-goutte':['Expression','la goutte d’eau qui fait déborder le vase','压垮骆驼的最后一根稻草（字面：让水杯溢出的那一滴水）','« Cette hausse, c’est la goutte d’eau qui fait déborder le vase. »',0],
't-493':['Le saviez-vous ?','L’article 49.3','宪法第 49 条第 3 款：政府可以让法案不经表决通过；议员可用不信任动议回击，过半数则政府下台。','2027 年预算靠它在 12 月 16 日、18 日先后通过。',1]}};
function pop(id){{const el=document.getElementById(id);if(!el)return;const [k,h,z,e,b]=POPS[id];const d=document.createElement('span');d.className='pop';d.innerHTML=`<span class="pk ${{b?'b':''}}">${{k}}</span><h4>${{h}}</h4><span class="pz">${{z}}</span><p class="pe">${{e}}</p>`+(b?'<span class="pa"><span>在侧栏查看更多小知识</span></span>':'<span class="pa"><span class="pri">+ 生词本</span><span>🔊 听</span></span>');if(b){{d.classList.add('r');d.style.right='-12px'}}else d.style.left='-14px';d.style.top='calc(100% + 12px)';el.appendChild(d)}}
function openTab(t){{document.body.classList.add('dr-open');document.querySelectorAll('[data-tab]').forEach(b=>b.classList.toggle('on',b.dataset.tab===t));document.querySelectorAll('[data-panel]').forEach(p=>p.classList.toggle('on',p.dataset.panel===t))}}
document.querySelectorAll('[data-tab]').forEach(b=>b.onclick=()=>openTab(b.dataset.tab));document.querySelector('.dr-x').onclick=()=>document.body.classList.remove('dr-open');
const q=new URLSearchParams(location.search);if(q.get('tab'))openTab(q.get('tab'));if(q.get('pop'))pop(q.get('pop'));
</script>
<footer><span class="hand">Maison Noix</span><span>关于我们</span><span>投稿与纠错</span><span>新闻来源说明</span><span>联系我们</span></footer>
</html>'''
open(os.path.join(S,'manif.html'),'w').write(html)
