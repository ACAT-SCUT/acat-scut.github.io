"""Original schematic examples for the five subject guides. Values are illustrative."""
from pathlib import Path
from html import escape
from math import atan2, sin, cos

INK, MUTED, BLUE, TEAL, AMBER = '#163958','#536d81','#296ba9','#00847f','#bc5426'
ICE, MINT, LINE, WARM = '#e5effa','#d8f1ee','#c4d6e4','#fbe9dc'
out = []

def label(x,y,value,c=INK,size=15,w=550,align='middle'):
    out.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{w}" text-anchor="{align}">{escape(str(value))}</text>')

def box(x,y,w,h,c,r=4,stroke='none'):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{stroke}"/>')

def path(d,c=MUTED,w=1.5,dash='none',fill='none'):
    out.append(f'<path d="{d}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}" fill="{fill}"/>')

def dot(x,y,c,r=3):
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')

def arrow(x,y,a,b,c=BLUE):
    angle=atan2(b-y,a-x)
    path(f'M{x} {y}L{a} {b}',c,1.8)
    for sign in (-1,1):
        path(f'M{a} {b}l{-7*cos(angle+.49*sign):.1f} {-7*sin(angle+.49*sign):.1f}',c,1.8)

def save(key,title):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="420" viewBox="0 0 500 210">
<title>{escape(title)}</title>
<rect width="500" height="210" fill="#f6f9fc"/>
<g font-family="Arial, PingFang SC, Microsoft YaHei, sans-serif" stroke-linecap="round" stroke-linejoin="round">
{chr(10).join(out)}
</g></svg>'''
    (Path(__file__).resolve().parents[1]/'site/assets'/f'reading-{key}.svg').write_text(svg+'\n')
    out.clear()

def ts():
    label(182,26,'历史观测 · 48 小时',BLUE,16,650)
    label(398,26,'未来预测 · 24 小时',TEAL,16,650)
    box(327,39,144,122,'#ecf7f5')
    for y in [55,86,117,148]:
        path(f'M39 {y}H471',LINE,1,'3 4')
    path('M39 39V161H476',MUTED,1.2)
    label(20,69,'订',MUTED,14)
    label(20,87,'单',MUTED,14)
    label(20,105,'量',MUTED,14)
    past=[135,124,96,68,91,111,109,93,53,74,107,127,136,128,109,76,87,111,105,85,60,84,112,124,130]
    future=[130,120,96,70,82,101,97,75,61,78,105,121,128]
    def pts(values,x,step):
        return ' '.join(f'{x+i*step} {v}' for i,v in enumerate(values))
    band=[(327+i*12,y-(i+4)) for i,y in enumerate(future)]+[(327+i*12,y+i+4) for i,y in reversed(list(enumerate(future)))]
    path('M'+' '.join(f'{x} {y}' for x,y in band)+'Z','none',0,fill='#b9e6df')
    path('M'+pts(past,39,12),BLUE,2.6)
    for i,v in enumerate(past):dot(39+12*i,v,BLUE,2.4)
    path('M'+pts(future,327,12),TEAL,2.6,'6 4')
    path('M327 33V165',AMBER,1.5,'4 4')
    dot(327,130,AMBER,4)
    label(327,186,'现在',AMBER,14,650)
    label(407,186,'今天',TEAL,14)
    label(111,186,'前天',BLUE,14)
    label(250,186,'昨天',BLUE,14)
    path('M183 39V165',LINE,1.2,'3 3')
    save('ts','根据过去两天的订单量预测未来一天的需求')

def power():
    label(250,26,'完成同一批计算任务的用电量',INK,16,650)
    for y,title,vals in [(48,'原方案',[80,30,10]),(101,'优化后',[70,20,10])]:
        label(77,y+23,title,INK,15,600,'end')
        x=90
        for n,c in zip(vals,[BLUE,TEAL,'#62788c']):
            box(x,y,n*2.5,34,c,2)
            label(x+n*1.25,y+23,n,'white',15,650)
            x+=n*2.5
        label(x+10,y+23,f'{sum(vals)} kWh',INK,15,650,'start')
    for x,name,c in [(91,'计算设备',BLUE),(222,'制冷',TEAL),(318,'供电损耗','#62788c')]:
        box(x,162,13,13,c,2)
        label(x+20,174,name,MUTED,14,550,'start')
    save('power','计算设备和制冷系统共同节电，示例总用电量从 120 降至 100 千瓦时')

def scheduling():
    label(24,27,'绿电供应',TEAL,15,650,'start')
    for i,h in enumerate([9,9,16,27,40,48,51,46,34,24,14,9]):
        box(110+i*30,65-h,25,h,TEAL if h>32 else '#a7d8d4',2)
    for x in [110,200,290,380,470]:
        path(f'M{x} 70V169',LINE,1,'3 3')
    for y,n in [(79,'原排期'),(126,'调整后')]:
        label(91,y+20,n,INK,15,600,'end')
        box(110,y,360,31,ICE)
        box(110,y,86,31,BLUE)
        label(153,y+21,'在线推理','white',14)
    box(350,79,90,31,'#f7dfc9')
    label(395,100,'批量训练',AMBER,14)
    box(230,126,90,31,TEAL)
    label(275,147,'批量训练','white',14)
    arrow(352,104,315,123,AMBER)
    for x,h in [(110,'06:00'),(200,'09:00'),(290,'12:00'),(380,'15:00'),(470,'18:00')]:
        label(x,188,h,MUTED,13)
    save('scheduling','在同一集群上将可调整的训练作业移至绿电供应充足的时段')

def llm():
    box(18,16,464,35,ICE)
    label(250,39,'提问　图书馆周日几点闭馆？',INK,16,650)
    for x,t,desc,c,bg in [(24,'大语言模型','理解问题',BLUE,ICE),(187,'检索工具','查询开放公告',TEAL,MINT),(350,'大语言模型','依据公告作答',BLUE,ICE)]:
        box(x,77,126,57,bg,6)
        label(x+63,99,t,c,16,650)
        label(x+63,121,desc,MUTED,14)
    arrow(87,53,87,73)
    arrow(154,105,183,105,TEAL)
    arrow(317,105,346,105,TEAL)
    arrow(413,138,413,158)
    box(18,162,464,34,MINT)
    label(250,184,'回答　根据本周开放公告，周日 21:00 闭馆。',TEAL,15,650)
    save('llm','智能体调用工具检索公告，再由大模型根据查询结果回答问题')

def fl():
    box(154,12,192,51,ICE,7)
    label(250,33,'中心服务器',BLUE,16,650)
    label(250,52,'聚合各设备的模型更新',MUTED,14)
    for i,(x,n) in enumerate([(81,'手机'),(250,'摄像头'),(419,'边缘网关')]):
        a=180+i*70
        arrow(a-10,68,x-10,121,BLUE)
        arrow(x+10,121,a+10,68,TEAL)
        box(x-63,127,126,66,MINT,6)
        label(x,148,n,INK,15,650)
        for j,h in enumerate([[10,15,8,18,13,6],[6,7,11,12,18,16],[18,8,15,6,10,17]][i]):
            box(x-47+7*j,179-h,5,h,TEAL,1)
        label(x+26,176,'本地训练',TEAL,13,600)
    label(68,72,'下发模型',BLUE,14,650)
    label(433,72,'上传更新',TEAL,14,650)
    save('fl','服务器下发模型，各设备在本地训练，仅向服务器回传模型更新')

if __name__ == '__main__':
    ts()
    power()
    scheduling()
    llm()
    fl()
