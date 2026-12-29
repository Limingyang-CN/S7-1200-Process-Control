from pathlib import Path
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
with (root / 'data/03_Cascade_Control/02_液位压力串级控制.csv').open(encoding='utf-8-sig') as f:
    rows = csv.reader(f)
    headers = next(rows)
    columns = dict(zip(headers, zip(*[list(map(float, r)) for r in rows])))
time = columns[headers[1]]
x = [(t-time[0])/1000 for t in time]
fig, axes = plt.subplots(2, 1, figsize=(11, 5), sharex=True)
fig.subplots_adjust(left=.09, right=.97, bottom=.13, top=.85, hspace=.32)
fig.text(.09, .92, 'Level–pressure cascade', fontsize=16, weight='bold', color='#142f48')
for ax, key, title in zip(axes, ['液位', '压力'], ['Level  /  MD1304', 'Pressure  /  MD1204']):
    pv, = [v for k,v in columns.items() if k.startswith(key+'实际值')]
    sp, = [v for k,v in columns.items() if k.startswith(key+'设定值')]
    ax.plot(x,pv,color='#007c83',lw=1.9,label='Measured')
    ax.step(x,sp,where='post',color='#ce5928',lw=1.5,ls='--',label='Setpoint')
    ax.set_title(title,loc='left',fontsize=10,color='#294660',weight='bold')
    ax.grid(color='#e1e9ed',lw=.7)
    ax.set_axisbelow(True)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=6,colors='#34546b')
    ax.set_xlim(0,round(x[-1]))
    ax.margins(y=.13)
    ax.axvline(x[6],color='#8d9da8',lw=1,ls=':')
peak = max(range(len(x)),key=columns['液位实际值[%MD1304]'].__getitem__)
value = columns['液位实际值[%MD1304]'][peak]
axes[0].scatter(x[peak],value,color='#007c83',s=22,zorder=5)
axes[0].annotate(f'{value:.2f} at {x[peak]:.0f} s',(x[peak],value),xytext=(12,1),textcoords='offset points',color='#005d60',fontsize=10)
axes[0].legend(loc='lower right',bbox_to_anchor=(1,1.08),ncol=2,frameon=False)
axes[1].set_xlabel('Elapsed time (s)',color='#34546b')
fig.savefig(root/'docs/images/cascade.png',dpi=145)
