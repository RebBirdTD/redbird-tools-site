#!/usr/bin/env python3
"""生成 docs/*.html。改文案或加页面时改下面的 PAGES，再运行 python3 tools/docs.py。"""
import os,re
from PIL import Image
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');B='https://rebbirdtd.github.io/redbird-tools-site/'
GH='https://github.com/RebBirdTD/SillyTavern-RedBird-Tools'
L=lambda s,t:f'<a href="{s}.html">{t}</a>'
def ol(*x):return '<ol>'+''.join(f'<li>{i}</li>' for i in x)+'</ol>'
def dl(*x):return '<dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in x)+'</dl>'
def img(n,alt,cls='',lazy=False):
  w,h=Image.open(f'{R}/img/docs/{n}.webp').size
  return f'<img{f" class={cls}" if cls else ""} src="../img/docs/{n}.webp" width="{w}" height="{h}" alt="{alt}"{" loading=lazy" if lazy else ""}>'
SG='<div class="sg" role="group" aria-label="选择设备"><button type="button" data-v="d">电脑</button><button type="button" data-v="p">手机</button></div>'
# 切换按钮只用在「电脑和手机位置不一样」的整屏图上；内容一样的只放一张图（one）
def pv(t,d,p):return f'<div class="pv"><div class="bar"><span>{t}</span>{SG}</div><div class="st d">{d}</div><div class="st p">{p}</div></div>'
def one(x,t=''):return '<div class="pv one">'+(f'<div class="bar"><span>{t}</span></div>' if t else '')+f'<div class="st">{x}</div></div>'
def pic(n,alt):
  w,h=Image.open(f'{R}/img/docs/{n}-d.webp').size;a,b=Image.open(f'{R}/img/docs/{n}-p.webp').size
  return f'<picture><source media="(max-width:700px)" srcset="../img/docs/{n}-p.webp" width="{a}" height="{b}"><img src="../img/docs/{n}-d.webp" width="{w}" height="{h}" alt="{alt}" loading="lazy"></picture>'
def marks(n,alt,pts,cls=''):return f'<div class="mk {cls}">'+img(n,alt)+''.join(f'<i style="left:{x}%;top:{y}%">{k+1}</i>' for k,(x,y) in enumerate(pts))+'</div>'
def legend(*x):return '<ol class="lg">'+''.join(f'<li><b>{a}</b>{b}</li>' for a,b in x)+'</ol>'
def side(im,*x):return '<div class="two">'+im+legend(*x)+'</div>'
CROWN='<svg viewBox="0 0 24 24"><path d="M2 7l5 4 5-7 5 7 5-4-2 12H4z"/></svg>'
MSG='<svg class="ln" viewBox="0 0 24 24"><path d="M4 5h16v11H11l-5 4v-4H4z"/></svg>'
SLI='<svg class="ln" viewBox="0 0 24 24"><path d="M3 6h10M19 6h2M3 12h3M12 12h9M3 18h12M16 4v4M9 10v4M18 16v4"/></svg>'
def tag(c,t,d):return f'<div><span class="tg {c}">{t}</span><p>{d}</p></div>'
def vid(n,w,h,alt,cls=''):return f'<video class="{cls}" src="../video/{n}.mp4" poster="../img/{n}.webp" width="{w}" height="{h}" muted loop playsinline preload="none" aria-label="{alt}"></video>'
LOOK='同一段聊天依次换外观、对白颜色、背景图、字号和字体'
WHERE=pv('聊天工具箱在这里',img('where-d','顶栏最右边的工具箱图标，点开后面板在右边'),img('where-p','右上角的工具箱图标'))
COPY='<div class="copy"><code>'+GH+'</code><button type="button">复制</button></div>'
P=lambda *x:''.join(f'<p>{i}</p>' for i in x)

ICON='<svg viewBox="0 0 24 24" aria-hidden="true"><path class="o" d="M4 7h16M4 12h16M4 17h16"/><path class="x" d="M6 6l12 12M18 6L6 18"/></svg>'
# 页面：(文件名, 页名, 一句话, 搜索词, [(锚点, 小节名, 搜索词, 正文)])
PAGES=[
('install','安装和更新','复制一个地址就能装，电脑和手机的步骤一样。','下载 地址',[
 ('install','安装','怎么装 下载 仓库 地址 扩展',
  one(vid('install',1200,884,'点扩展，安装扩展程序，粘贴地址，确认安装'))+ol('在酒馆顶栏点「扩展」，再点「安装扩展程序」。','粘贴下面这个地址，点「只给我安装」，再点「Yes, install it」。'+COPY,'刷新页面，弹窗里选「打开三栏界面」。')+P('没看到弹窗，就点输入框旁边的魔法棒，选「打开红鸟三栏界面」。')),
 ('update','更新','新版本 检查更新 旧版',
  P('有新版本时，左栏「首页」旁边的版本号会变成「更新」按钮，点它就能更新，更新完刷新页面。','想自己检查，就去「扩展 › 红鸟工具箱」最下面点「检查更新」。')),
 ('failed','装不上，或者更新完还是旧版','失败 VPN 缓存 重装 卸载 更新不了',
  ol('刷新页面，再清一下浏览器缓存。','安装和更新都要连上 GitHub。在运行酒馆的那台设备上打开 VPN，再试一次。','还是不行，就在「管理扩展程序」里删掉红鸟工具箱，再重新安装。设置会保留。')),
 ('need','支持哪些酒馆和设备','版本 手机 TT TauriTavern 电脑 要求 兼容',
  P('电脑和手机都能用，酒馆和 TauriTavern 都支持。酒馆建议用 1.20，1.19 也能用，更早的版本没有测过。')),
]),
('index','界面导览','从哪里导入角色卡、找回聊天、换预设、查看花费。','三栏 在哪 入口',[
 ('open','打开三栏界面','开启 魔法棒 没反应',P('点输入框旁边的魔法棒，选「打开红鸟三栏界面」。下面讲的都是打开以后的样子。')),
 ('areas','每一块是什么','左栏 顶栏 菜单 导入 存档 人设',
  pv('三栏界面',marks('tour-d','三栏界面分成左栏、顶栏、聊天和聊天工具箱四块',[(2.2,3),(20.5,3),(20.5,14),(67.2,3)],'num')+legend(('左栏','导入文件，打开全局工具箱、预设和世界书，找回最近的聊天。'),('顶栏','换存档、开新聊天。右边的图标是这个聊天用的预设、模型、世界书和人设。'),('聊天','看消息、发消息。'),('聊天工具箱','看这张卡用了哪些设置、每轮花了多少。点顶栏最右边的图标打开。')),
   marks('tour-p','手机顶栏的四个按钮',[(5.1,8.4),(71.8,8.4),(82.6,8.4),(93.8,8.4)])+legend(('菜单','点开就是左栏，导入文件、全局工具箱和世界书都在里面。'),('存档','换到这张卡的另一个存档。'),('人设','看这个聊天用的人设，也可以换一个。'),('聊天工具箱','看这张卡用了哪些设置、每轮花了多少。'))+'<p class="cap">点 ☰ 以后</p>'+img('tour-side','手机上展开的左栏','',1))),
 ('toolboxes','聊天工具箱和全局工具箱有什么区别？','备份 管理 角色 模型 正则 扩展 脚本',
  dl(('聊天工具箱','只管正在聊的这个聊天和这张卡。'),('全局工具箱','管装进酒馆的所有东西，包括角色、模型、预设、人设、世界书、正则、美化、扩展、脚本和备份。'))),
 ('search','在首页搜索','查找 找卡 找存档 搜不到',
  P('在首页的搜索框里输入几个字，就能同时找角色卡、存档、世界书、预设、正则、脚本、人设、美化和扩展。点一下结果就能打开。')+one(pic('search','在首页搜索「岚」，找到一张角色卡和四个存档'))+'<h3>搜不到时去哪儿找？</h3>'+dl(('聊天里的某句话','打开那个聊天，点输入框旁边的 ☰，用「查找聊天记录」。'),('世界书条目','打开那本世界书，在里面搜。'),('很久以前的存档','这里只找最近聊过的 200 个和置顶的。更早的，从那张卡的存档列表里找。'),('角色卡自带的正则和脚本','打开那张卡的角色档案看。'))+P('打开了文件夹，或者点了「管理」时，只会搜角色卡。')),
 ('back','换回原版界面','原版 关掉 关闭',P('点左栏最下面的「原版界面」。想回来时，再从魔法棒里打开。')),
]),
('card','角色档案','看这张卡用了哪些设置，也可以给它单独换预设、模型、人设和美化。','聊天工具箱',[
 ('open','打开角色档案','在哪 入口',P('打开一个聊天，点右上角的工具箱图标，选「角色档案」。')+WHERE),
 ('inside','能看到什么','缺什么 有问题 需要注意 世界书 正则 脚本 扩展',
  one(side(marks('card','岚烛的角色档案',[(3.6,34.5),(3.6,57.3),(3.6,76.9),(3.6,92)],'num'),('世界书','这张卡绑定的世界书，每本有几条、开了几条。'),('预设和模型','现在用的是哪个，可以给这张卡单独换。'),('用户人设','这个聊天里你是谁。'),('美化','这张卡用哪套美化。再往下还有正则、脚本和扩展。')))
  +'<h3>这张卡有问题时</h3>'+P('最上面会多出「需要注意」，比如世界书还没导入、脚本还没允许运行。每个问题旁边都有处理的按钮。')+one('<img class="nar" src="../img/qa-need.webp" alt="角色档案顶部的需要注意" loading="lazy">')),
 ('bind','只给这张卡换预设、模型或美化','绑定 单独设置 自动切换 每张卡 取消绑定 解除 人设 背景',
  P('点开「预设」右边的框，选一个。以后打开这张卡会自动换上，离开时换回全局。模型和美化也是这样选。')
  +one(side(marks('bind','预设选择框展开后的菜单',[(16,25.2),(16,35),(16,45)],'num'),('全局','不单独设，和其他卡用一样的。想取消绑定就选它。'),('让所有卡都用','把现在这个预设设成全局，这张卡也改成跟着全局。没有单独设置的卡都会跟着换。'),('绑定到「岚烛」','在这里面选，就只给岚烛用。')))
  +dl(('人设','也是这样选。旁边标着「本存档」时，换人设只影响这个存档。想让这张卡的所有聊天都用，再选「绑定到本卡」。'),('背景','只给现在这个存档用，新开的聊天要再选一次。'),('模型','要先连上 API 才能选，而且只支持聊天补全（Chat Completion）。'))),
 ('reset','全部改回全局','取消绑定 恢复 重置',P('点页面下面的「全部改回全局」，会先列出要改哪些，确认后才改。卡里自带的世界书、正则和脚本不变，这个存档的背景也不变。')),
 ('tags','名字旁边的标签是什么意思？','全局 本卡 本存档 本预设 当前 颜色 金色 绿色 蓝色 图例',
  P('看标签就知道，这个设置是所有卡共用，还是只给这张卡用。')+'<div class="tags">'+tag('glo',CROWN+'全局','没单独设置的卡都用它')+tag('card','<img src="../img/face-rowan.webp" alt="">本卡','只有这张卡用')+tag('card',MSG+'本存档','只有这个存档用')+tag('card',SLI+'本预设','用这个预设时才用')+tag('now','当前','这个聊天正在用')+'</div>'),
 ('panel','在酒馆自己的面板里换，会影响绑定吗？','原版面板 改掉',dl(('预设、模型和美化','不会。在那里改的是全局，下次打开这张卡时，还是用你给它绑定的那个。'),('人设和背景','会。这两项和酒馆的面板是同一份设置，在哪边改都一样。'))),
]),
('costs','花费明细','看每一轮花了多少钱，Token 用在哪里，AI 收到了什么。','聊天工具箱 扣费 贵',[
 ('round','看这一轮花了多少','多少钱 金额 费用 扣费 缓存',P('在聊天工具箱里选「花费明细」。用红鸟适配美化时，也可以直接点某一楼的花费，电脑上在头像下面，手机上在名字下面。')+one(img('costs-1','这一轮花了 0.014 美元，输入 6878 Token，回复 593 Token','nar')+'<p class="cap">红框里的「查看输入明细」，就是下一节的内容。</p>')),
 ('input','看 AI 收到了什么','提示词 上下文 Token 世界书 关键词 为什么触发 原文',P('点「查看输入明细」，能看到世界书、角色卡、聊天记录各占多少。点开其中一行，可以看发给 AI 的原文。里面有好几条时，再点一条。')+one(img('costs-2','输入明细：世界书 3867，角色卡 1345，聊天记录 1292，人设 340，预设 34','nar'))+P('世界书条目如果是被最近聊天里的关键词触发的，会写出是哪个词。')),
 ('none','为什么没有金额，或者没有明细？','不显示 没有记录 看不到',dl(('只有 Token，没有金额','有些 API 不会告诉工具箱花了多少钱，这时只能显示 Token 用量。'),('没有每一轮的明细','只支持聊天补全（Chat Completion）。刚装好时，要先发一条消息才会有。'))),
 ('history','以前的记录能看多久？','历史 统计 楼层 清除',dl(('每一楼花了多少','点「按楼层查看详细统计」。装工具箱以前的回复没有记录。'),('发给 AI 的原文','每个存档只留最近 2 轮，存在这个浏览器里。换浏览器或清除网站数据后就看不到了。'))),
]),
('worldbook','世界书','在一个列表里查看、开关和编辑世界书条目。','lorebook 设定',[
 ('edit','查看和编辑条目','打开 开关 切换 新建 修改 条目',P('点左栏的「世界书」，手机上先点左上角的 ☰。一般会直接打开这张卡绑定的那本，没有的话就点「选择世界书」。')+one(pic('worldbook','世界书「萤火森林」的条目列表'))+ol('点最左边的开关，开启或关闭这一条。','点条目的名称，展开来编辑。','想看别的世界书，点书名旁边的「切换」。')),
 ('dots','蓝点和绿点','常驻 关键字 触发 颜色',dl(('<i class="dot b"></i>常驻','不用等关键字出现，一般每轮都会发给 AI。条目设了触发概率或者预算不够时，也可能不发。'),('<i class="dot g"></i>关键字','通常是聊天里出现了它的关键字，才会发给 AI。想知道是哪个词，去'+'<a href="costs.html#input">花费明细</a>'+'里看。'))),
 ('scope','哪些聊天会用到这本世界书？','全局世界书 绑定 停用',dl(('绑定了角色卡','和这张卡聊天时才用。书名下面会写绑定了谁。'),('全局世界书','所有角色的聊天都会用。如果它是某张卡绑定的书，进别的卡时会自动停用。点书名旁边的「⋯」可以设为全局，或取消全局。只想让某张卡不用它，就在那张卡的角色档案里关掉。'))),
 ('version','提示「世界书版本不一致」怎么办？','版本冲突 覆盖 更新 作者',P('卡里自带的世界书，和你现在用的这本内容不一样。通常是你改过条目，或者作者更新了卡。在角色档案的「世界书」里可以先点开，看是哪些条目不同。')+dl(('用作者的版本','你自己加的条目会被移除。选「用角色卡版本覆盖当前世界书」。'),('保留现在这本','选「用当前世界书更新角色卡」，以后导出的卡也会带上它。'))+P('两种做法都会先自动备份，可以在全局工具箱的「备份」里恢复。')),
]),
('looks','美化','换外观、对白颜色、字体和字号，也能调背景图的深浅。','主题 好看',[
 ('change','换外观、颜色和字体','主题 深色 浅色 护眼 字号 大小 上传字体 对白 强调色 头像',
  one(vid('tip-look0',1200,960,LOOK,'big')+vid('tip-look1',990,1020,LOOK,'sm'))+P('打开左栏的「全局工具箱」，选「美化」。手机上先点左上角的 ☰。')
  +one(side(marks('looks-panel','全局美化面板',[(2.6,11.8),(2.6,34.6),(2.6,84.3)],'num'),('外观','选「深色」「浅色」或「护眼」。这三套都是红鸟适配美化。'),('自定义','调强调色、对白颜色和字号。手机上要点一下才展开。'),('聊天字体','选一款，或者点「添加字体」上传自己的字体文件。')))),
 ('background','背景图太暗，或者看不清字','遮罩 浓度 原图 太花',P('在「自定义」里找到「背景图遮罩」，选「自己调」，再调浓度。默认盖的是黑色，觉得暗就调低，看不清字就调高。')),
 ('nochange','为什么有些设置改了没变化？','没生效 没反应 别的美化',P('对白颜色、聊天字体和背景图遮罩，只在用红鸟适配美化时生效，也就是上面的「深色」「浅色」「护眼」。用别的美化时，由那套美化决定。')),
 ('onecard','只给一张卡换美化','单独 绑定',P('在角色档案里选，做法见<a href="card.html#bind">只给这张卡换预设、模型或美化</a>。')),
]),
]
# 并进别的页面的旧网址
MOVED={'search':'index.html#search','bind':'card.html#bind','scope':'card.html#tags'}
def nav(cur):
  o='<label class="sb"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M16 16l5 5"/></svg><input type="search" placeholder="搜索使用说明" aria-label="搜索使用说明"></label><ul class="pages">'
  for s,t,_,k,se in PAGES:
    c=s==cur
    o+=f'<li{" class=cur" if c else ""} data-k="{t} {k}"><a href="{s}.html"{" aria-current=page" if c else ""}>{t}</a><ul>'+''.join(f'<li data-k="{h} {kk}"><a href="{"" if c else s+".html"}#{i}">{h}</a></li>' for i,h,kk,_ in se)+'</ul></li>'
  return o+f'</ul><p class="no" hidden>这里还没写到。可以去<a href="{GH}#readme">完整说明</a>里找，或者看看<a href="../features.html">大家常问</a>。</p>'
for s,t,d,k,se in PAGES:
  url=B+'docs/'+('' if s=='index' else s+'.html')
  toc='<details class="here"><summary>本页内容'+'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></summary>'+''.join(f'<a href="#{i}">{h}</a>' for i,h,_,_ in se)+'</details>'
  b=''.join(f'<section id="{i}"><h2>{h}</h2>{x}</section>' for i,h,_,x in se)
  open(f'{R}/docs/{s}.html','w').write(f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t} · 红鸟工具箱功能说明</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<link rel="icon" href="../favicon.svg?v=2">
<link rel="stylesheet" href="docs.css?v=2">
</head>
<body>
<header><div class="lo"><a class="logo" href="../"><img src="../favicon.svg?v=2" width="28" height="28" alt="">红鸟工具箱</a><a class="sec" href="./">功能说明</a></div><div class="r"><a class="pl" href="./" aria-current="true">功能说明</a><a class="pl" href="../features.html">大家常问</a><button class="mb" type="button" aria-expanded="false" aria-controls="toc" aria-label="菜单和目录">ICON</button><a class="en" href="../en/" lang="en" hreflang="en" aria-label="English home page">EN</a></div></header>
<div class="w"><aside id="toc"><nav aria-label="功能目录">{nav(s)}</nav><div class="ot"><a href="../features.html">大家常问</a><a href="../en/" lang="en" hreflang="en">English</a></div></aside>
<main><h1>{t}</h1><p class="d">{d}</p>
{toc}{b}
</main></div>
<script src="docs.js?v=2"></script>
</body></html>
'''.replace('ICON',ICON))
for s,to in MOVED.items():
  open(f'{R}/docs/{s}.html','w').write(f'<!DOCTYPE html><html lang="zh-CN"><meta charset="utf-8"><title>红鸟工具箱功能说明</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url={to}"><a href="{to}">这一页搬到这里了</a></html>\n')
print(len(PAGES),'pages')
