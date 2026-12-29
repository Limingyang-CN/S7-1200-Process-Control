# -*- coding: utf-8 -*-
"""v05 浅色底图 v6（美化版）：仅视觉，控件坐标与功能完全不变。
配色：bg #F2F7FD, card #FFFFFF, tint #E3F1FF,
border #C9DCEE, text #16324F, blue #075DB8, cyan #087D83, red #B42318
"""
from PIL import Image, ImageDraw, ImageFont
import os

BG='#F2F7FD'; CARD='#FFFFFF'; TINT='#E3F1FF'; SOFT='#EDF5FF'
BORDER='#C9DCEE'; LINE='#DCEAF7'
TEXT='#16324F'; BLUE='#075DB8'; CYAN='#087D83'; RED='#B42318'; MUT='#5B7A99'

def F(sz, bold=False):
    p = 'C:/Windows/Fonts/msyhbd.ttc' if bold else 'C:/Windows/Fonts/msyh.ttc'
    return ImageFont.truetype(p, sz)

def rrect(d, xy, r=9, fill=None, outline=None, w=1):
    d.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=w)

def ctext(d, cx, y, s, font, fill):
    w = d.textlength(s, font=font)
    d.text((cx - w/2, y), s, font=font, fill=fill)

def header(im, d, title, sub):
    d.rectangle((16,8,21,54), fill=BLUE)
    d.text((32,6), title, font=F(26,True), fill=BLUE)
    d.text((32,44), sub, font=F(12), fill=MUT)
    d.line([(16,62),(1008,62)], fill=BORDER, width=2)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'generated')
os.makedirs(OUT, exist_ok=True)

# ==================== 首页 bg_monitor_light_v6 ====================
im = Image.new('RGB', (1024,600), BG)
d = ImageDraw.Draw(im)
header(im, d, '水箱液位监控', '变频泵液位单回路 · S7-1200 · 1024x600')
# 导航按钮（DOP Invisible 按钮 856,4,132,52）
rrect(d,(856,6,988,52),r=8,fill=BLUE,outline=BLUE)
# 通信状态灯底板（DOP Invisible 灯 659,13,180,40）
rrect(d,(659,11,839,55),r=7,fill=TINT,outline=BORDER)
d.text((558,22), 'PLC 通信', font=F(15), fill=TEXT)

# 左列 PV
rrect(d,(16,72,468,208),fill=CARD,outline=BORDER)
d.text((36,86), '实际液位 PV', font=F(19,True), fill=TEXT)
d.text((300,146), '%', font=F(24,True), fill=BLUE)
# 液位设定
rrect(d,(16,220,468,376),fill=CARD,outline=BORDER)
d.text((36,232), '液位设定', font=F(18,True), fill=BLUE)
rrect(d,(28,258,456,370),r=8,fill=SOFT,outline=LINE)
d.text((44,266), '当前 SP %', font=F(15), fill=TEXT)
d.text((44,320), '待提交 %', font=F(15), fill=TEXT)
rrect(d,(231,317,345,357),r=5,fill=CARD,outline=BORDER)
rrect(d,(352,317,446,357),r=6,fill=BLUE,outline=BLUE)
# 手动给定
rrect(d,(16,388,468,512),fill=CARD,outline=BORDER)
d.text((36,398), '手动给定', font=F(18,True), fill=BLUE)
rrect(d,(28,424,456,506),r=8,fill=SOFT,outline=LINE)
d.text((44,432), '当前值 %', font=F(15), fill=TEXT)
d.text((44,474), '待提交 %', font=F(15), fill=TEXT)
rrect(d,(229,471,345,511),r=5,fill=CARD,outline=BORDER)
rrect(d,(352,471,446,511),r=6,fill=BLUE,outline=BLUE)

# 右列三段小卡
def trio(y0,y1,header,labels,ylab):
    rrect(d,(486,y0,1008,y1),fill=CARD,outline=BORDER)
    d.text((506,y0+8), header, font=F(16,True), fill=TEXT)
    for x,w,lab in zip((498,666,834),(156,156,158),labels):
        rrect(d,(x,y0+34,x+w,y1-10),r=8,fill=SOFT,outline=LINE)
        ctext(d,x+w/2,ylab,lab,F(12),TEXT)
trio(72,196,'工频段读数（原码）',['流量','压力','液位'],114)
trio(208,332,'变频段读数（原码）',['流量','压力','液位 %'],250)
# 运行监控
rrect(d,(486,344,1008,448),fill=CARD,outline=BORDER)
d.text((506,352), '运行监控', font=F(16,True), fill=TEXT)
for x,w,lab in zip((498,666,834),(156,156,158),('频率反馈 原码','PID 输出 %','模式请求')):
    rrect(d,(x,372,x+w,440),r=8,fill=SOFT,outline=LINE)
    ctext(d,x+w/2,376,lab,F(12),TEXT)
# 操作提示
rrect(d,(486,460,1008,512),fill=CARD,outline=BORDER)
d.text((506,470), '操作请求仅发送给 PLC，执行结果以回读为准，停止请求优先。', font=F(12), fill=MUT)
d.text((506,488), '模式切换与数值提交受 PLC 许可控制，详细诊断见第二页。', font=F(12), fill=MUT)

# 底部操作条（标签与按钮分离，彻底消除遮挡）
rrect(d,(16,520,1008,598),fill=CARD,outline=BORDER)
d.text((32,524), '泵启停', font=F(11,True), fill=MUT)
d.text((420,524), '模式选择', font=F(11,True), fill=MUT)
d.text((701,524), '实际模式', font=F(11,True), fill=MUT)
d.text((791,524), '运行命令反馈', font=F(11,True), fill=MUT)
rrect(d,(32,544,182,596),r=7,fill=BLUE,outline=BLUE)      # 启动
rrect(d,(196,544,346,596),r=7,fill=RED,outline=RED)       # 停止
rrect(d,(420,544,540,596),r=7,fill=CYAN,outline=CYAN)     # 手动
rrect(d,(552,544,672,596),r=7,fill=BLUE,outline=BLUE)     # 自动
rrect(d,(701,544,781,596),r=7,fill=TINT,outline=BORDER)   # MW1512
rrect(d,(791,544,1001,596),r=7,fill=TINT,outline=BORDER)  # 运行命令反馈灯
im.save(OUT+'/bg_monitor_light_v6.bmp')
im.save(OUT+'/bg_monitor_light_v6.png')
print('monitor v6 ok')

# ==================== 第二页 bg_pid_light_v6 ====================
im = Image.new('RGB', (1024,600), BG)
d = ImageDraw.Draw(im)
header(im, d, '液位趋势与控制状态', '液位趋势 · PID 状态与许可诊断')
# 回前页（709,8,86,40）与通信状态灯（856,4,132,48）
rrect(d,(705,6,799,50),r=7,fill=TINT,outline=BORDER)
rrect(d,(856,6,988,52),r=7,fill=TINT,outline=BORDER)
# 顶部 4 卡
for x,s in ((16,'实际液位 PV %'),(264,'当前液位设定 SP %'),(512,'PID 输出 %'),(760,'实际模式 MW1512')):
    rrect(d,(x,72,x+240,190),fill=CARD,outline=BORDER)
    d.text((x+16,82), s, font=F(15,True), fill=TEXT)
d.text((776,168), '0 停用 · 3 自动 · 4 手动', font=F(11), fill=MUT)
# 参数 5 卡
for x,w,s in ((16,188,'Kp 比例增益'),(210,188,'Ti 积分时间 (s)'),(404,188,'Td 微分时间 (s)'),(598,188,'PID 故障'),(792,188,'故障码 Hex')):
    rrect(d,(x,200,x+w,306),fill=CARD,outline=BORDER)
    d.text((x+12,206), s, font=F(13,True), fill=TEXT)
for x,y,w,h in ((34,222,168,60),(228,222,168,60),(422,222,168,60),(616,228,168,48),(810,222,178,60)):
    rrect(d,(x,y,x+w,y+h),r=6,fill=SOFT,outline=LINE)
# 中部：水箱 + 趋势
rrect(d,(16,316,330,478),fill=CARD,outline=BORDER)
d.text((32,324), '水箱液位 · MD1000 实时 0~100%', font=F(13), fill=TEXT)
rrect(d,(86,352,256,470),r=6,fill=SOFT,outline=LINE)
# 水箱旁刻度 0/25/50/75/100% 与刻度线
for pct in (100, 75, 50, 25, 0):
    yy = int(352 + (100 - pct) * 118 / 100)
    d.line((78, yy, 86, yy), fill=MUT, width=1)
    d.text((38, yy - 7), '%d%%' % pct, font=F(10), fill=TEXT)
# 水箱右侧实时百分比读数框
rrect(d,(262,394,326,430),r=5,fill=SOFT,outline=LINE)
d.text((266,432), 'PV %', font=F(10), fill=MUT)
rrect(d,(346,316,1008,478),fill=CARD,outline=BORDER)
d.text((362,324), '液位趋势 · MD1000 · 1s 采样/5min · 上 0~100% / 下 0~15% 放大', font=F(13), fill=TEXT)
rrect(d,(360,350,1000,428),r=4,fill=CARD,outline=LINE)
rrect(d,(360,432,1000,470),r=4,fill=CARD,outline=LINE)
# 诊断
rrect(d,(16,488,1008,592),fill=CARD,outline=BORDER)
d.text((32,496), '许可诊断', font=F(15,True), fill=BLUE)
labs=['PLC 运行保持','运行命令反馈','手动给定允许','HMI 控制允许','PLC 心跳','PID 运行许可','启停条件']
for i,s in enumerate(labs):
    x=24+i*138
    ctext(d,x+67,516,s,F(11),TEXT)
    rrect(d,(x,538,x+134,578),r=6,fill=TINT,outline=BORDER)
im.save(OUT+'/bg_pid_light_v7.bmp')
im.save(OUT+'/bg_pid_light_v7.png')
print('pid v7 ok')
