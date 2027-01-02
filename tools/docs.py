#!/usr/bin/env python3
"""生成 docs/*.html。改文案或加页面时改下面的 PAGES，再运行 python3 tools/docs.py。"""
import os,re
from PIL import Image
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');B='https://rebbirdtd.github.io/redbird-tools-site/'
GH='https://github.com/RebBirdTD/SillyTavern-RedBird-Tools'
L=lambda s,t:f'<a href="{s}.html">{t}</a>'
def ol(*x):return '<ol>'+''.join(f'<li>{i}</li>' for i in x)+'</ol>'
def dl(*x):return '<dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in x)+'</dl>'
def sec(h,b):return f'<section><h2>{h}</h2>{b}</section>'
def img(n,alt,cls='',lazy=False):
  w,h=Image.open(f'{R}/img/docs/{n}.webp').size
  return f'<img{f" class={cls}" if cls else ""} src="../img/docs/{n}.webp" width="{w}" height="{h}" alt="{alt}"{" loading=lazy" if lazy else ""}>'
SG='<div class="sg" role="group" aria-label="选择设备"><button type="button" data-v="d">电脑</button><button type="button" data-v="p">手机</button></div>'
def pv(d,p,cap='演示'):
  return f'''<div class="pv"><div class="bar"><span>{cap}</span>{SG}</div><div class="st d">{d}</div><div class="st p">{p}</div></div>'''
def shot(n,alt,cls=''):return pv(img(n+'-d',alt+'，电脑版',cls),img(n+'-p',alt+'，手机版'))
def marks(n,alt,pts):return '<div class="mk">'+img(n,alt)+''.join(f'<i style="left:{x}%;top:{y}%">{k+1}</i>' for k,(x,y) in enumerate(pts))+'</div>'
def legend(*x):return '<ol class="lg">'+''.join(f'<li><b>{a}</b>{b}</li>' for a,b in x)+'</ol>'
CROWN='<svg viewBox="0 0 24 24"><path d="M2 7l5 4 5-7 5 7 5-4-2 12H4z"/></svg>'
MSG='<svg class="ln" viewBox="0 0 24 24"><path d="M4 5h16v11H11l-5 4v-4H4z"/></svg>'
SLI='<svg class="ln" viewBox="0 0 24 24"><path d="M3 6h10M19 6h2M3 12h3M12 12h9M3 18h12M16 4v4M9 10v4M18 16v4"/></svg>'
def tag(c,t,d):return f'<div><span class="tg {c}">{t}</span><p>{d}</p></div>'
def vid(n,w,h):return f'<video src="../video/{n}.mp4" poster="../img/{n}.webp" width="{w}" height="{h}" muted loop playsinline preload="none" aria-label="同一段聊天依次换外观、对白颜色、背景图、字号和字体"></video>'
OPEN='打开一个聊天，点顶栏最右边的工具箱图标。'

# 组名 -> [(文件名, 页名, 一句话, 搜索时的其他叫法, 正文)]；正文是 None 的是站内别的页面
PAGES=[
('开始使用',[
 ('../#install','安装',None,'下载 更新',None),
 ('index','界面导览','三栏界面里每一块是什么，要找的东西在哪儿。','三栏 左栏 顶栏 原版界面 入口 在哪',
  pv(marks('tour-d','三栏界面，电脑版',[(14.3,2.6),(46.3,2.6),(44,55),(80.5,2.6)])+legend(('左栏','导入文件，打开全局工具箱、预设、世界书等面板，也能找回最近的聊天。'),('顶栏','换存档、开新聊天。右边的图标是这个聊天用的预设、模型、世界书和人设。'),('聊天','看消息、发消息。'),('聊天工具箱','看这张卡用了哪些设置、每轮花了多少。点顶栏最右边的工具箱图标打开。')),
     marks('tour-p','三栏界面，手机版',[(6.5,8),(71.5,8),(82.5,8),(93.5,8)])+legend(('菜单','点 ☰ 展开左栏，导入文件、全局工具箱和世界书都在里面。'),('存档','换到这张卡的另一个存档。'),('人设','看这个聊天用的人设，也可以换一个。'),('聊天工具箱','看这张卡用了哪些设置、每轮花了多少。')),'三栏界面')
  +sec('两个工具箱管的东西不一样',dl(('聊天工具箱','只管正在聊的这个聊天和角色卡。'),('全局工具箱','管装进酒馆的所有东西，包括角色、模型、预设、人设、世界书、正则、美化、扩展、脚本和备份。')))
  +sec('打开或关掉三栏界面',ol('点输入框旁边的魔法棒，选「打开红鸟三栏界面」。','想换回酒馆原来的样子，点左栏最下面的「原版界面」。'))),
 ('search','首页搜索','输入几个字，就能同时搜角色卡、存档、世界书、预设、正则、脚本、人设、美化和扩展。','查找 找卡',
  shot('search','在首页搜索「奇」，找到两张角色卡、一个预设和一个人设')
  +sec('怎么用',ol('在首页的搜索框里输入几个字。','点上面的分类，可以只看角色、预设或人设。','点一下结果就能打开。关掉以后，搜索结果还在。')+'<p class="af">打开了文件夹，或者点了「管理」时，只会搜角色卡。</p>')
  +sec('搜不到什么',''+dl(('聊天里的某句话','打开那个聊天，点输入框旁边的 ☰，用「查找聊天记录」。'),('世界书条目','打开那本世界书，在里面搜。'),('很久以前的存档','这里只找最近聊过的 200 个和置顶的。更早的，从那张卡的存档列表里找。'),('角色卡自带的正则和脚本','打开那张卡的角色档案看。')))),
]),
('角色卡',[
 ('card','角色档案','看这张卡用了哪些世界书、预设、模型、人设和美化，也可以直接改。','聊天工具箱 需要注意 缺什么 脚本 正则',
  shot('card','岚烛的角色档案','nar')
  +sec('怎么打开',ol(OPEN,'选「角色档案」。'))
  +sec('里面有什么',dl(('需要注意','只在发现问题时出现，比如世界书还没导入、脚本还没允许运行。每个问题旁边都有处理的按钮。'),('世界书','这张卡绑定的世界书，每本有几条、开了几条。'),('预设和模型、用户人设、美化','现在用的是哪个。点开可以'+L('bind','换成别的，只给这张卡用')+'。'),('正则、脚本、扩展','这张卡用到的正则和脚本，以及它需要的扩展。'),('改过的设置','这张卡自己设过哪些，可以一次全部改回全局。')))
  +sec('名字旁边的「本卡」「全局」','<p>它们标明这个设置是只给这张卡用，还是和别的卡共用。每种标签的意思见'+L('scope','全局和本卡')+'。</p>')),
 ('bind','绑定到角色卡','给一张卡单独选预设、模型、人设或美化。打开这张卡时自动换上，离开时换回全局。','绑定预设 绑定模型 取消绑定 解除 自动切换 每张卡',
  shot('bind','给岚烛选预设','nar')
  +sec('怎么绑定',ol('在聊天工具箱里打开'+L('card','角色档案')+'。','点「预设」右边的框，在「绑定到『卡名』」下面选一个，马上就会换上。','模型和美化也是这样选。模型要先连上 API 才能选，而且只支持聊天补全（Chat Completion）。')+'<p class="af">人设多一步：先在列表里选好人设，再点开同一个框，选「绑定到本卡」。</p>')
  +sec('怎么取消绑定','<p>点开同一个框，选最上面的「全局」。人设选的是「使用全局人设」。想一次取消全部，就点页面下面的「全部改回全局」。</p>')
  +sec('想让别的卡也用它','<p>点开同一个框，选「让所有卡都用『预设名』」。它会变成全局预设，没有单独设置的卡都会跟着换，这张卡也改成跟着全局。</p>')
  +sec('在酒馆自己的面板里换，会改掉绑定吗？','<p>不会。在那里改的是全局设置，当前聊天会先用上，下次打开这张卡时，还是用你给它绑定的那个。美化要回到首页才看得到变化，因为聊天里显示的还是这张卡自己的美化。</p>')),
 ('scope','全局和本卡','名字旁边的小标签，标明它是不是正在用，以及对哪些聊天生效。','标签 颜色 当前 本存档 本预设 金色 绿色 蓝色 图例',
  '<div class="pv"><div class="bar"><span>五种标签</span></div><div class="st"><div class="tiles">'+tag('now','当前','这个聊天正在用')+tag('glo',CROWN+'全局','没单独设置的卡都用它')+tag('card','<img src="../img/face-rowan.webp" alt="">本卡','只有这张卡用')+'</div><div class="tiles two">'+tag('card',MSG+'本存档','只有这个存档用')+tag('card',SLI+'本预设','用这个预设时才用')+'</div></div></div>'
  +sec('在界面里是这样','<div class="ex"><figure>'+img('scope-1','预设库里的三个预设','',1)+'<figcaption>「轻快对话」是这个聊天正在用的预设，「日常均衡」是全局预设。</figcaption></figure><figure>'+img('scope-2','角色档案里的预设和模型','',1)+'<figcaption>岚烛单独设了预设和模型，别的卡不受影响。</figcaption></figure></div>')
  +sec('我改的是哪一个？',dl(('在角色档案里选预设、模型或美化','只给这张卡用，标「本卡」。'),('在角色档案里选背景','只给现在这个存档用，标「本存档」。'),('在酒馆自己的面板里改','改的是全局，没单独设置的卡都会跟着变。')))),
]),
('聊天',[
 ('costs','花费明细','看每一轮花了多少钱，Token 用在了哪里，以及实际发给 AI 的内容。','Token 缓存 提示词 关键词触发 上下文 多少钱',
  shot('costs','一轮的输入明细：世界书、角色卡、聊天记录、人设和预设各占多少','nar')
  +sec('怎么看',ol('在聊天工具箱里选「花费明细」。直接点某一楼旁边的花费也可以。','点「查看输入明细」，看世界书、角色卡、聊天记录各占多少。','点开其中一行，看发给 AI 的原文。世界书条目如果是被最近聊天里的关键词触发的，会写出是哪个词。'))
  +sec('为什么没有显示金额？','<p>你用的接口没有返回花费时，这里只显示 Token 用量。</p>')+sec('为什么看不到每一轮的明细？','<p>每一轮的明细只支持聊天补全（Chat Completion）。刚装好工具箱时，要先发一条消息才会有。</p>')
  +sec('以前的还能看吗？','<p>每个存档最近 2 轮的原文会存在这个浏览器里，换浏览器或清除网站数据后就看不到了。存得太多时，会先清掉最久没打开的存档。每一楼花了多少，可以点「按楼层查看详细统计」。装工具箱以前的回复没有花费记录。</p>')),
]),
('预设、世界书、美化等',[
 ('worldbook','世界书','在一个列表里查看、开关和编辑世界书条目。','lorebook 条目 全局世界书 版本不一致 关键字 常驻 蓝点 绿点',
  shot('worldbook','世界书「萤火森林」的条目列表')
  +sec('怎么用',ol('点左栏的「世界书」。正在聊的卡绑定了世界书时，会直接打开那一本。','点条目左边的开关，开启或关闭这一条。点条目名称展开，就能编辑内容。','想看别的世界书，点书名旁边的「切换」。'))
  +sec('蓝点和绿点',dl(('<i class="dot b"></i>常驻','条目开着就会触发，不用等关键字出现。'),('<i class="dot g"></i>关键字','聊天里出现它的关键字时才会触发。想知道是哪个词触发的，去'+L('costs','花费明细')+'里看。')))
  +sec('哪些聊天会用到这本世界书？',dl(('绑定了角色卡','和这张卡聊天时才用。书名下面会写绑定了谁。'),('全局世界书','所有角色的聊天都会用。点书名旁边的「⋯」可以设为全局，或取消全局。只想让某张卡不用它，就在那张卡的角色档案里关掉。')))
  +sec('提示「世界书版本不一致」是什么意思？','<p>卡里自带的世界书，和你现在用的这本内容不一样。通常是你改过条目，或者作者更新了卡。选之前可以先点开，看是哪些条目不同。</p>'+dl(('想用作者的版本','选「用角色卡版本覆盖当前世界书」，你自己加的条目会被移除。'),('想把现在这本存进卡里','选「用当前世界书更新角色卡」，以后导出的卡也会带上它。'))+'<p>两种做法都会先自动备份，可以在全局工具箱的「备份」里恢复。</p>')),
 ('looks','美化','换外观、对白颜色、字体和字号，也能调背景图的深浅。','主题 字体 字号 颜色 背景图 遮罩 深色 浅色 护眼',
  pv(vid('tip-look0',1200,960),vid('tip-look1',990,1020)).replace(SG,'')
  +sec('怎么用',ol('打开左栏的「全局工具箱」，选「美化」。','在「全局美化」里选「深色」「浅色」或「护眼」。','在下面的「自定义」里调强调色、对白颜色和字号。手机上要先点开「自定义」。','想换字体，点开「自定义」里的「聊天字体」选一款。点「添加字体」可以上传自己的字体文件。'))
  +sec('背景图太暗怎么办？','<p>把「背景图遮罩」调淡一点。选「原图」就不盖遮罩，不过图里明暗对比强时，字可能会看不清。</p>')
  +sec('为什么有些设置改了没变化？','<p>对白颜色、聊天字体和背景图遮罩，只在用红鸟适配美化时生效。用别的美化时，由那套美化决定。</p>')
  +sec('只给一张卡换美化','<p>可以在角色档案里单独选，做法见'+L('bind','绑定到角色卡')+'。</p>')),
]),
('备份和排错',[('../features.html','大家常问',None,'更新 旧版 按钮点不动 误触 丢失 TT TauriTavern',None)]),
]
V='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'
def nav(cur):
  o='<label class="sb"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M16 16l5 5"/></svg><input type="search" placeholder="搜索功能" aria-label="搜索功能"></label>'
  for g,ps in PAGES:
    op=any(p[0]==cur for p in ps)
    o+=f'<details{" open" if op else ""}><summary>{g}{V}</summary><ul>'
    for s,t,_,k,b in ps:
      h=s if b is None else s+'.html'
      o+=f'<li><a href="{h}"{" aria-current=page" if s==cur else ""} data-k="{t} {k}">{t}</a></li>'
    o+='</ul></details>'
  return o+'<p class="no" hidden>没找到。换个词试试，或者看看<a href="../features.html">大家常问</a>。</p>'
flat=[(g,)+p for g,ps in PAGES for p in ps if p[4]]
for n,(g,s,t,d,k,b) in enumerate(flat):
  pr=flat[n-1] if n else None;nx=flat[n+1] if n+1<len(flat) else None
  foot='<nav class="nx" aria-label="上一页和下一页">'+(f'<a href="{pr[1]}.html">← {pr[2]}</a>' if pr else '<span></span>')+(f'<a href="{nx[1]}.html">{nx[2]} →</a>' if nx else '<a href="../features.html">大家常问 →</a>')+'</nav>'
  url=B+'docs/'+('' if s=='index' else s+'.html')
  open(f'{R}/docs/{s}.html','w').write(f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t} · 红鸟工具箱功能说明</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<link rel="icon" href="../favicon.svg?v=2">
<link rel="stylesheet" href="docs.css">
</head>
<body>
<header><a class="logo" href="../"><img src="../favicon.svg?v=2" width="28" height="28" alt="">红鸟工具箱</a><div class="r"><a class="pl" href="./" aria-current="true">功能说明</a><a class="pl" href="../features.html">大家常问</a><button class="mb" type="button" aria-expanded="false" aria-controls="toc" aria-label="菜单和目录"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="o" d="M4 7h16M4 12h16M4 17h16"/><path class="x" d="M6 6l12 12M18 6L6 18"/></svg></button><a class="en" href="../en/" lang="en" hreflang="en" aria-label="Switch to English">EN</a><a class="cta" href="../#install">一键安装</a></div></header>
<div class="w"><aside id="toc"><nav aria-label="功能目录">{nav(s)}</nav><div class="ot"><a href="../features.html">大家常问</a><a href="../en/" lang="en" hreflang="en">English</a></div></aside>
<main><p class="k">{g}</p><h1>{t}</h1><p class="d">{d}</p>
{b}
{foot}</main></div>
<script src="docs.js"></script>
</body></html>
''')
print(len(flat),'pages')
