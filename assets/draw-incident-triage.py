"""Regenerate the portfolio's incident triage illustration (requires matplotlib)."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig,ax=plt.subplots(figsize=(14,7.8),dpi=160)
fig.patch.set_facecolor('#F5F8FC')
ax.set(xlim=(0,14),ylim=(0,7.8))
ax.axis('off')
ax.text(.45,7.26,'CyberArk PAM | Incident triage',fontsize=23,fontweight='bold',color='#17384C')
ax.text(.47,6.86,'Evidence-led L2/L3 troubleshooting and controlled restoration',fontsize=11,color='#487180')
def card(x,y,w,h,num,title,desc,fill='#FFFFFF',border='#AEC4D3',fg='#17384C'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.05,rounding_size=.16',facecolor=fill,edgecolor=border,linewidth=1.5,zorder=2))
    ax.text(x+.17,y+h-.23,num,fontsize=10,fontweight='bold',color=fg,va='top',zorder=3)
    ax.text(x+.17,y+h-.56,title,fontsize=14,fontweight='bold',color=fg,va='top',zorder=3)
    ax.text(x+.17,y+.21,desc,fontsize=10,color=fg,va='bottom',linespacing=1.35,zorder=3)
def arr(a,b,color='#557B94'):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=15,linewidth=1.7,color=color,shrinkA=0,shrinkB=0,zorder=1))
card(.5,4.8,3.0,1.46,'01','Assess impact','Affected users, workflow,\nseverity and last known good')
card(3.83,4.8,3.0,1.46,'02','Isolate scope','One account, target group,\ncomponent or shared service')
card(7.16,4.8,3.0,1.46,'03','Collect evidence','Correlate events, status,\nrecent changes and baseline')
card(10.49,4.8,3.0,1.46,'04','Choose runbook','Select component; test\nleast disruptive hypothesis')
for x in [3.5,6.83,10.16]:arr((x,5.53),(x+.33,5.53))
card(.5,2.55,6.0,1.36,'RISK CHECK','Critical service or control concern?','Escalate immediately to incident, security or platform owners.',fill='#FFF4E7',border='#D9B682',fg='#77522E')
card(7.5,2.55,6.0,1.36,'05','Approved corrective action','Act only within authorized scope and reviewed change procedures.',fill='#E4F0EE',border='#9DBDB8',fg='#205F5C')
arr((12.0,4.8),(12.0,3.91))
arr((2.0,4.8),(2.0,3.91),color='#C78D47')
arr((6.5,3.23),(7.5,3.23),color='#C78D47')
ax.text(7.0,3.43,'approved',fontsize=9,color='#846342',ha='center',bbox=dict(facecolor='#F5F8FC',edgecolor='none',pad=.9))
card(7.5,.45,6.0,1.36,'06','Verify service & controls','Document observed results, monitoring and owner sign-off.',fill='#174B5A',border='#174B5A',fg='#FFFFFF')
arr((10.5,2.55),(10.5,1.81),color='#368674')
ax.text(.52,1.43,'READ-ONLY DIAGNOSIS FIRST',fontsize=11,fontweight='bold',color='#2F7383')
ax.text(.52,1.08,'Preserve evidence. Do not bypass PAM controls.',fontsize=11,color='#436075')
ax.text(.52,.73,'Independent reference workflow · not a production procedure',fontsize=9,color='#557184')
plt.subplots_adjust(left=0,right=1,top=1,bottom=0)
fig.savefig(Path(__file__).with_name('incident-triage.png'),facecolor=fig.get_facecolor())
