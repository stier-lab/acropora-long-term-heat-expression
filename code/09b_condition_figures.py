#!/usr/bin/env python3
"""Exploratory condition figures for LTH (added 2026-12-08; drawn in a Claude Science session).

Run from the repo root:  python3 code/09b_condition_figures.py
Needs: pandas, numpy, scipy, matplotlib, pyreadr (pip install pyreadr).
Reads data/processed/*.rds and output/tables/14_event_intervals.csv; writes PNGs and CSVs
to the current directory. Move outputs to figures/exploratory/ and output/tables/.
Exploratory: condition and source patch are confounded; tanks are shared; tests uncorrected.
"""
import os
# Plain matplotlib stand-ins for the Claude Science figure-style helpers used when drawing.
apply_figure_style = lambda **k: None
set_frame = panel_letter = goodness_arrow = lambda *a, **k: None
panel_crops = lambda *a, **k: {}
render_check = lambda *a, **k: {}

# ======================================================================
# Figure: condition score panels (with raw correlation grid)
# ======================================================================
import pandas as pd, numpy as np, matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from scipy import stats
import pyreadr
B=""
rd=lambda p: pyreadr.read_r(B+p)[None]
pam=rd("data/processed/pam_clean.rds"); col=rd("data/processed/color_clean.rds")
sym=rd("data/processed/symbiont_chl_clean.rds"); bw=rd("data/processed/buoyant_weight_clean.rds")
ev=pd.read_csv(B+"output/tables/14_event_intervals.csv")
fv=pam[pam.day==14].groupby("id").fv_fm.mean().rename("fv14")
c14=col[col.day==14].groupby("id").color_num.mean().rename("col14")
s15=sym[sym.biopsy_day==15].groupby("id").cells_per_cm2.mean().apply(np.log10).rename("logsym15")
D=bw[["id","treatment","wound","thicket","tank","pct_growth"]].drop_duplicates("id").set_index("id").join([fv,c14,s15])
for tr,nm in [("new_corallites_on_tip","rad"),("tip_extension","ext"),("tip_exist","tipx"),("pigment_over_wound","pig")]:
    e=ev[ev.trait==tr].set_index("id"); D[nm+"_day"]=pd.Series(np.where(e.event==1,e.event_day,16.0),index=e.index); D[nm+"_ev"]=e.event
M=["fv14","col14","logsym15"]
H=D[D.treatment=="31C"].copy()
Z=(H[M]-H[M].mean())/H[M].std(ddof=1); _,sv,vt=np.linalg.svd(Z.values,full_matrices=False); w=vt[0]*np.sign(vt[0][0]); H["cond"]=Z.values@w
W=H[H.wound=="yes"]
# raw correlation grid
rows=[("fv14","Fv/Fm, Day 14"),("col14","Colour, Day 14"),("logsym15","Symbionts, Day 15"),("cond","Condition score")]
cols=[("pig","Pigment\nreturns"),("tipx","New tip\nforms"),("ext","Tip\nextends"),("rad","Radial\ncorallites"),("growth","Growth\n(all 24)")]
G=np.zeros((4,5)); P=np.zeros((4,5)); out=[]
for i,(m,ml) in enumerate(rows):
    for j,(k,kl) in enumerate(cols):
        if k=="growth": r=stats.spearmanr(H[m],H.pct_growth); v=r.statistic; p=r.pvalue; meth="Spearman rho"; n=len(H)
        else: t=stats.kendalltau(W[m],W[k+"_day"]); v=-t.statistic; p=t.pvalue; meth="Kendall tau (sign flipped)"; n=len(W)
        G[i,j]=v; P[i,j]=p; out.append([ml,kl.replace("\n"," "),round(v,2),round(p,3),meth,n])
T=pd.DataFrame(out,columns=["measure","outcome","value (+ = healthier is sooner / grows more)","p","statistic","n"]); print(T.to_string(index=False))
T.to_csv("lth_condition_raw_correlations.csv",index=False)

apply_figure_style(sizes=(13, 11, 11), frame="none")
AMB, HEAT, INK, MUTE, GRID = "#3E8EDE", "#E8590C", "#1F2328", "#6B7280", "#E5E7EB"
# Methods:
# 1. Main experiment, 48 fragments (24 per temperature, half wounded). Condition measures: Fv/Fm on Day 14 (mean of readings), colour-card score on Day 14, log10 symbiont cells per cm2 on Day 15.
# 2. Panel a: Spearman correlations between each pair of measures, computed separately at 28 °C and 31 °C (n = 24 each).
# 3. Condition score: first principal component of the three measures, each standardised, computed on the 24 heated fragments only (91% of their variance; equal loadings). Higher = less bleached.
# 4. Panel b: Kendall's tau between condition score and the first day each healing stage was seen, wounded heated fragments (n = 12); stages not seen by Day 15 ranked last. Plotted as minus tau, so right = healthier corals reached the stage sooner.
# 5. Panel c: day radial corallites first appeared vs condition score, wounded heated fragments; letter = source patch.
# 6. Panel d: growth (% change in buoyant mass, Day 0-15) vs condition score, all 24 heated fragments; Spearman's rho pooled and after centring both on each patch's mean. Fragments share tanks, so p values are approximate.
# 7. Panel e: the same statistics for each raw measure and for the condition score: minus Kendall's tau for healing stages (wounded heated, n = 12), Spearman's rho for growth (all heated, n = 24); bold = p < 0.05. No correction for the 20 tests.
def frame(ax):
    for s in ["left","bottom"]: ax.spines[s].set_visible(True); ax.spines[s].set_color(MUTE); ax.spines[s].set_linewidth(0.9)
    for s in ["top","right"]: ax.spines[s].set_visible(False)
    ax.tick_params(colors=MUTE, length=4, width=0.8)
def head(ax,t,sub):
    ax.set_title(t,loc="left",fontsize=13,fontweight="bold",color=INK,pad=26)
    ax.text(0,1.04,sub,transform=ax.transAxes,color=MUTE,fontsize=11)
fig = plt.figure(figsize=(12.5, 14.2))
gs = fig.add_gridspec(3, 2, height_ratios=[1,1,0.95], hspace=0.62, wspace=0.42, left=0.11, right=0.97, top=0.89, bottom=0.06)

ax=fig.add_subplot(gs[0,0]); frame(ax)
pairs=[("fv14","col14","Fv/Fm & colour"),("fv14","logsym15","Fv/Fm & symbionts"),("col14","logsym15","Colour & symbionts")]
for i,(a,b,lab) in enumerate(pairs):
    ra=stats.spearmanr(D[D.treatment=="28C"][a],D[D.treatment=="28C"][b]).statistic
    rh=stats.spearmanr(D[D.treatment=="31C"][a],D[D.treatment=="31C"][b]).statistic
    y=2-i; ax.plot([ra,rh],[y,y],color=GRID,lw=3,zorder=1)
    ax.scatter([ra],[y],s=130,color=AMB,zorder=3); ax.scatter([rh],[y],s=130,color=HEAT,zorder=3)
    ax.text(rh,y+0.28,f"{rh:.2f}",color=HEAT,ha="center",fontsize=11); ax.text(ra,y+0.28,f"{ra:.2f}",color=AMB,ha="center",fontsize=11)
ax.axvline(0,color=GRID,lw=1,zorder=0)
ax.set_yticks([2,1,0]); ax.set_yticklabels([p[2] for p in pairs],color=INK); ax.set_xlim(-0.3,1.05); ax.set_ylim(-0.5,2.75)
ax.set_xlabel("Spearman correlation between measures",color=MUTE)
head(ax,"Under heat, the three measures move together","At 28 °C they barely vary, so they don't covary")
ax.text(0.30,0.52,"● 28 °C",color=AMB,transform=ax.transAxes,fontsize=11); ax.text(0.30,0.42,"● 31 °C",color=HEAT,transform=ax.transAxes,fontsize=11)

ax=fig.add_subplot(gs[0,1]); frame(ax)
st=[("pig","Pigment returns"),("tipx","New tip forms"),("ext","Tip extends"),("rad","Radial corallites")]
for i,(k,lab) in enumerate(st):
    t=stats.kendalltau(W.cond,W[k+"_day"]); v=-t.statistic; y=3-i
    c=HEAT if t.pvalue<0.05 else "#F4B183"
    ax.plot([0,v],[y,y],color=c,lw=2.5); ax.scatter([v],[y],s=110,color=c,zorder=3)
    ax.text(0.95,y,f"τ = {t.statistic:+.2f}\np = {t.pvalue:.2f}",va="center",ha="left",color=MUTE,fontsize=10)
ax.axvline(0,color=MUTE,lw=0.8)
ax.set_yticks([3,2,1,0]); ax.set_yticklabels([s[1] for s in st],color=INK); ax.set_xlim(-0.6,1.3); ax.set_xticks([-0.5,0,0.5]); ax.set_ylim(-0.6,3.6)
ax.set_xlabel("← healthier = later    healthier = sooner →",color=MUTE)
head(ax,"Only the last step tracks condition","Wounded corals at 31 °C, n = 12")

ax=fig.add_subplot(gs[1,0]); frame(ax)
d=W.copy().sort_values("cond"); d["y"]=np.where(d.rad_ev==1,d.rad_day,17.0); placed={}; yy=[]
for _,r in d.iterrows():
    o=placed.setdefault(r.y,[]); dy=next((c for c in [0,0.4,-0.4,0.8] if all(abs(r.cond-c0)>0.45 or abs(c-o0)>0.35 for c0,o0 in o)),0.8)
    o.append((r.cond,dy)); yy.append(r.y+dy)
d["yy"]=yy
ax.axhspan(16.4,17.6,color="#F3F4F6",lw=0,zorder=0)
for y_ in [12,13,14,15]: ax.axhline(y_,color=GRID,lw=0.8,zorder=1)
for _,r in d.iterrows():
    ax.scatter(r.cond,r.yy,s=300,color=HEAT,edgecolor="white",lw=1.3,zorder=3)
    ax.text(r.cond,r.yy,r.thicket.upper(),color="white",ha="center",va="center",fontsize=9.5,fontweight="bold",zorder=4)
ax.set_yticks([12,13,14,15,17]); ax.set_yticklabels(["Day 12","Day 13","Day 14","Day 15","Not by\nDay 15"],color=MUTE)
ax.set_ylim(11.4,17.75); ax.set_xlim(-2.8,2.9)
ax.set_xlabel("Condition score  →  less bleached",color=MUTE)
head(ax,"Healthier heated corals formed radial corallites","4 of 12 did; 3 of them from patch C")
ax.annotate("Patch A and D corals bleached most;\n1 of 8 formed radial corallites",xy=(-1.33,16.75),xytext=(-2.65,15.25),color=MUTE,fontsize=10.5,arrowprops=dict(arrowstyle="-",color=MUTE,lw=0.8))

ax=fig.add_subplot(gs[1,1]); frame(ax)
for _,r in H.iterrows():
    filled = r.wound=="yes"
    ax.scatter(r.cond,r.pct_growth,s=260,color=HEAT if filled else "white",edgecolor=HEAT,lw=1.6,zorder=3)
    ax.text(r.cond,r.pct_growth,r.thicket.upper(),color="white" if filled else HEAT,ha="center",va="center",fontsize=9,fontweight="bold",zorder=4)
rp=stats.spearmanr(H.cond,H.pct_growth)
cw=H.cond-H.groupby("thicket").cond.transform("mean"); gw=H.pct_growth-H.groupby("thicket").pct_growth.transform("mean")
rw=stats.spearmanr(cw,gw)
ax.set_xlim(-2.8,2.9); ax.set_xlabel("Condition score  →  less bleached",color=MUTE); ax.set_ylabel("Growth, Day 0–15 (%)",color=MUTE)
head(ax,"Growth: weak overall, clearer within patches",f"All 24 heated: ρ = {rp.statistic:.2f} (p = {rp.pvalue:.2f}); within patch: ρ = {rw.statistic:.2f} (p = {rw.pvalue:.2f})")
ax.text(0.98,0.05,"● wounded   ○ unwounded",color=HEAT,transform=ax.transAxes,ha="right",fontsize=10.5)

# e: raw correlation grid
ax=fig.add_subplot(gs[2,:])
cmap=LinearSegmentedColormap.from_list("bw",["#9CA3AF","#FFFFFF",HEAT])
ax.imshow(G,cmap=cmap,vmin=-0.8,vmax=0.8,aspect="auto")
for i in range(4):
    for j in range(5):
        ax.text(j,i-0.12,f"{G[i,j]:+.2f}",ha="center",va="center",fontsize=13,color=INK,fontweight="bold" if P[i,j]<0.05 else "normal")
        ax.text(j,i+0.22,f"p = {P[i,j]:.2f}",ha="center",va="center",fontsize=10,color=MUTE)
ax.set_xticks(range(5)); ax.set_xticklabels([c[1] for c in cols],color=INK); ax.xaxis.tick_top()
ax.set_yticks(range(4)); ax.set_yticklabels([r[1] for r in rows],color=INK)
ax.axhline(2.5,color=INK,lw=1.2); ax.axvline(3.5,color="white",lw=4)
for s in ax.spines.values(): s.set_visible(False)
ax.tick_params(length=0)
ax.set_title("Each raw measure tells the same story",loc="left",fontsize=13,fontweight="bold",color=INK,pad=58)
ax.text(0,1.19,"Healing stages: −Kendall's τ, wounded heated corals (n = 12). Growth: Spearman's ρ, all heated corals (n = 24).  Orange = healthier corals were sooner or grew more; bold = p < 0.05; 20 tests, uncorrected.",
        transform=ax.transAxes,color=MUTE,fontsize=10.5)

fig.text(0.04,0.972,"Under heat, how bleached a coral got predicts whether it finished regrowing",fontsize=16,fontweight="bold",color=INK)
fig.text(0.04,0.948,"Fv/Fm, colour and symbiont density collapse into one condition score at 31 °C (91% of variation). It tracks the final regrowth step, not the early ones.",fontsize=11.5,color=MUTE)
fig.text(0.04,0.012,"Condition and source patch are confounded (patch C stayed healthiest), so genotype, site and symbiont type are not separated. Exploratory; n = 12–24, tanks shared.",fontsize=10,color=MUTE)
fig.savefig("lth_condition_score_panels.png", dpi=180)
print(render_check(fig, final_width_in=12.5, min_pt=8))
plt.close(fig)

# ======================================================================
# Figure: heated-only scatter + regression lines
# ======================================================================
import pandas as pd, numpy as np, matplotlib.pyplot as plt, pyreadr
from scipy import stats
B=""
rd=lambda p: pyreadr.read_r(B+p)[None]
pam=rd("data/processed/pam_clean.rds"); col=rd("data/processed/color_clean.rds")
sym=rd("data/processed/symbiont_chl_clean.rds"); bw=rd("data/processed/buoyant_weight_clean.rds")
ev=pd.read_csv(B+"output/tables/14_event_intervals.csv")
fv=pam[pam.day==14].groupby("id").fv_fm.mean().rename("fv14")
c14=col[col.day==14].groupby("id").color_num.mean().rename("col14")
s15=sym[sym.biopsy_day==15].groupby("id").cells_per_cm2.mean().apply(np.log10).rename("logsym15")
D=bw[["id","treatment","wound","thicket","tank","pct_growth"]].drop_duplicates("id").set_index("id").join([fv,c14,s15])
for tr,nm in [("new_corallites_on_tip","rad"),("tip_extension","ext")]:
    e=ev[ev.trait==tr].set_index("id"); D[nm+"_day"]=pd.Series(np.where(e.event==1,e.event_day,16.0),index=e.index); D[nm+"_ev"]=e.event
M=["fv14","col14","logsym15"]
H=D[D.treatment=="31C"].copy()
Z=(H[M]-H[M].mean())/H[M].std(ddof=1); _,sv,vt=np.linalg.svd(Z.values,full_matrices=False); w=vt[0]*np.sign(vt[0][0]); H["cond"]=Z.values@w
W=H[H.wound=="yes"]
apply_figure_style(sizes=(12, 11, 10), frame="none")
HEAT, INK, MUTE = "#E8590C", "#1F2328", "#6B7280"
# Methods:
# 1. Heated (31 °C) fragments of the main experiment. Fv/Fm on Day 14 (mean of readings), colour-card score on Day 14, log10 symbiont cells per cm2 on Day 15; condition score = first principal component of the three, standardised, on the 24 heated fragments.
# 2. Columns 1-2: wounded heated fragments (n = 12); y = first day the stage was seen in daily scoring; fragments without it by Day 15 are plotted at 16 (open circles) and enter the line at 16, so slopes understate a later true day. Points sharing a day and nearly the same x are drawn a little apart vertically; the fit uses the true values.
# 3. Column 3: growth (% change in buoyant mass, Day 0-15) for all 24 heated fragments (filled = wounded, open = unwounded).
# 4. Line: ordinary least-squares fit with its 95% confidence band; Pearson's r and p printed. Fragments share tanks (4 per temperature), so p values are approximate; 12 tests, uncorrected. Letter = source patch.
rows=[("fv14","Fv/Fm, Day 14","Fv/Fm"),("col14","Colour score, Day 14","Colour score"),("logsym15","Symbionts, Day 15\n(log10 cells/cm²)","log10 symbionts per cm²"),("cond","Condition score\n(PC1 of all three)","Condition score")]
cols=[("rad_day","Day radial corallites appeared",W,(11.4,17.4),[12,13,14,15,16]),
      ("ext_day","Day tip extension began",W,(7.2,17.6),[8,10,12,14,16]),
      ("pct_growth","Growth, Day 0–15 (%)",H,(4,20.5),None)]
fig,axs=plt.subplots(4,3,figsize=(12.5,14.5))
for i,(m,ml,xl) in enumerate(rows):
    for j,(y,yl,d,ylim,yt) in enumerate(cols):
        ax=axs[i,j]
        for s in ["left","bottom"]: ax.spines[s].set_visible(True); ax.spines[s].set_color(MUTE)
        for s in ["top","right"]: ax.spines[s].set_visible(False)
        ax.tick_params(colors=MUTE,length=3)
        x=d[m].values; yy=d[y].values
        b1,b0=np.polyfit(x,yy,1); r,p=stats.pearsonr(x,yy)
        xs=np.linspace(x.min(),x.max(),100); n=len(x); s=np.sqrt(np.sum((yy-(b0+b1*x))**2)/(n-2))
        se=s*np.sqrt(1/n+(xs-x.mean())**2/np.sum((x-x.mean())**2)); tq=stats.t.ppf(0.975,n-2)
        c=HEAT if p<0.05 else "#9CA3AF"
        ax.fill_between(xs,b0+b1*xs-tq*se,b0+b1*xs+tq*se,color=c,alpha=0.12,lw=0); ax.plot(xs,b0+b1*xs,color=c,lw=2)
        filled=(d.wound=="yes").values if y=="pct_growth" else (d[y.replace("_day","_ev")]==1).values
        # vertical nudge for near-ties
        span=x.max()-x.min(); plot_y=yy.astype(float).copy()
        if y!="pct_growth":
            order=np.argsort(x); placed=[]
            for k in order:
                for dy in [0,0.35,-0.35,0.7,-0.7]:
                    if all(not(abs(x[k]-x[q])<0.07*span and abs(yy[k]+dy-plot_y[q])<0.3) for q in placed): plot_y[k]=yy[k]+dy; break
                placed.append(k)
        for xi,yi,fi,pt in zip(x,plot_y,filled,d.thicket):
            ax.scatter(xi,yi,s=150,color=HEAT if fi else "white",edgecolor=HEAT,lw=1.4,zorder=3)
            ax.text(xi,yi,pt.upper(),color="white" if fi else HEAT,ha="center",va="center",fontsize=8.5,fontweight="bold",zorder=4)
        ax.set_ylim(*ylim)
        if yt: ax.set_yticks(yt); ax.set_yticklabels([str(t) if t<16 else "not by\n15" for t in yt],color=MUTE)
        ax.set_title(f"r = {r:+.2f}, p = {p:.3f}",loc="left",fontsize=10.5,color=INK if p<0.05 else MUTE,fontweight="bold" if p<0.05 else "normal",pad=4)
        ax.set_xlabel(xl,color=MUTE,fontsize=10)
        if j==0: ax.set_ylabel(ml,color=INK,fontsize=11,rotation=0,ha="right",va="center",labelpad=14)
for j,(y,yl,*_) in enumerate(cols): fig.text([0.27,0.585,0.865][j],0.925,yl,ha="center",fontsize=12.5,fontweight="bold",color=INK)
fig.text(0.02,0.985,"Heated corals: condition measures against regrowth timing and growth",fontsize=16,fontweight="bold",color=INK,va="top")
fig.text(0.02,0.962,"Orange line = p < 0.05; grey = not. Band = 95% CI of the fit. Open circles in the first two columns did not reach the stage by Day 15 (plotted at 16).",fontsize=11,color=MUTE,va="top")
fig.text(0.02,0.008,"31 °C only: n = 12 wounded (columns 1–2), 24 in all (column 3); letter = source patch. Tanks shared and 12 tests uncorrected, so p values are approximate. Condition and source patch are confounded.",fontsize=10,color=MUTE)
fig.tight_layout(rect=(0.03,0.02,1,0.915))
fig.savefig("lth_condition_scatter_regressions.png",dpi=180)
print(render_check(fig, final_width_in=12.5, min_pt=8))
plt.close(fig)

# ======================================================================
# Figure: both temperatures, within-temperature scaled x, regression lines
# ======================================================================
import pandas as pd, numpy as np, matplotlib.pyplot as plt, pyreadr
from scipy import stats
B=""
rd=lambda p: pyreadr.read_r(B+p)[None]
pam=rd("data/processed/pam_clean.rds"); col=rd("data/processed/color_clean.rds")
sym=rd("data/processed/symbiont_chl_clean.rds"); bw=rd("data/processed/buoyant_weight_clean.rds")
ev=pd.read_csv(B+"output/tables/14_event_intervals.csv")
fv=pam[pam.day==14].groupby("id").fv_fm.mean().rename("fv14")
c14=col[col.day==14].groupby("id").color_num.mean().rename("col14")
s15=sym[sym.biopsy_day==15].groupby("id").cells_per_cm2.mean().apply(np.log10).rename("logsym15")
D=bw[["id","treatment","wound","thicket","tank","pct_growth"]].drop_duplicates("id").set_index("id").join([fv,c14,s15])
for tr,nm in [("new_corallites_on_tip","rad"),("tip_extension","ext")]:
    e=ev[ev.trait==tr].set_index("id"); D[nm+"_day"]=pd.Series(np.where(e.event==1,e.event_day,16.0),index=e.index); D[nm+"_ev"]=e.event
M=["fv14","col14","logsym15"]
# standardise within temperature; condition score = PC1 within each temperature, oriented so that + = higher Fv/Fm
for t in ["28C","31C"]:
    idx=D.treatment==t; Zt=(D.loc[idx,M]-D.loc[idx,M].mean())/D.loc[idx,M].std(ddof=1)
    for m in M: D.loc[idx,m+"_z"]=Zt[m]
    _,svt,vtt=np.linalg.svd(Zt.values,full_matrices=False); wt=vtt[0]*np.sign(vtt[0][0]); sc=Zt.values@wt
    D.loc[idx,"cond_z"]=sc/sc.std(ddof=1); print(t,"within-temp PC1 var",round((svt**2/sum(svt**2))[0],2),dict(zip(M,wt.round(2))))
apply_figure_style(sizes=(12, 11, 10), frame="none")
AMB, HEAT, INK, MUTE = "#3E8EDE", "#E8590C", "#1F2328", "#6B7280"; TC={"28C":AMB,"31C":HEAT}
# Methods:
# 1. All 48 fragments of the main experiment. Fv/Fm on Day 14 (mean of readings), colour-card score on Day 14, log10 symbiont cells per cm2 on Day 15.
# 2. x axes: each measure standardised within its temperature (0 = that temperature's mean, 1 = one SD), so both temperatures share an axis while each is judged against its own spread. Condition score = first principal component of the three standardised measures within each temperature (91% of variance at 31 °C, 36% at 28 °C), rescaled to SD units.
# 3. Columns 1-2: wounded fragments (12 per temperature); y = first day the stage was seen; fragments without it by Day 15 plotted at 16 (open) and fitted at 16. Near-tied points drawn a little apart vertically; fits use true values.
# 4. Column 3: growth (% change in buoyant mass, Day 0-15), 24 fragments per temperature (filled = wounded, open = unwounded).
# 5. Lines: ordinary least-squares fit within each temperature with 95% confidence band; Pearson's r and p. Solid = p < 0.05. Tanks shared; 24 tests, uncorrected. Letter = source patch.
rows=[("fv14_z","Fv/Fm, Day 14"),("col14_z","Colour score, Day 14"),("logsym15_z","Symbionts, Day 15"),("cond_z","Condition score\n(PC1 within temperature)")]
cols=[("rad_day","Day radial corallites appeared",True,(11.4,18.6),[12,13,14,15,16]),
      ("ext_day","Day tip extension began",True,(7.2,19.6),[8,10,12,14,16]),
      ("pct_growth","Growth, Day 0–15 (%)",False,(3,31),None)]
fig,axs=plt.subplots(4,3,figsize=(12.5,15),sharex=True)
res=[]
for i,(m,ml) in enumerate(rows):
    for j,(y,yl,wonly,ylim,yt) in enumerate(cols):
        ax=axs[i,j]
        for s in ["left","bottom"]: ax.spines[s].set_visible(True); ax.spines[s].set_color(MUTE)
        for s in ["top","right"]: ax.spines[s].set_visible(False)
        ax.tick_params(colors=MUTE,length=3); ax.axvline(0,color="#F0F0F0",lw=1,zorder=0)
        dd=D[D.wound=="yes"] if wonly else D
        for k,t in enumerate(["28C","31C"]):
            d=dd[dd.treatment==t]; x=d[m].values.astype(float); yy=d[y].values.astype(float); c=TC[t]
            if np.unique(x).size>1 and np.unique(yy).size>1:
                b1,b0=np.polyfit(x,yy,1); r,p=stats.pearsonr(x,yy); n=len(x)
                xs=np.linspace(x.min(),x.max(),100); s=np.sqrt(np.sum((yy-(b0+b1*x))**2)/(n-2))
                se=s*np.sqrt(1/n+(xs-x.mean())**2/np.sum((x-x.mean())**2)); tq=stats.t.ppf(0.975,n-2)
                ax.fill_between(xs,b0+b1*xs-tq*se,b0+b1*xs+tq*se,color=c,alpha=0.10,lw=0)
                ax.plot(xs,b0+b1*xs,color=c,lw=2.2 if p<0.05 else 1.4,ls="-" if p<0.05 else "--")
                txt=f"r = {r:+.2f}, p = {p:.2f}"; res.append([ml.replace("\n"," "),yl,t,round(r,2),round(p,3),n])
            else: txt,p="no variation",1; res.append([ml.replace("\n"," "),yl,t,None,None,len(x)])
            ax.text(0.03,0.97-0.085*k,("28 °C  " if t=="28C" else "31 °C  ")+txt,transform=ax.transAxes,va="top",color=c,fontsize=9.5,fontweight="bold" if p<0.05 else "normal")
            filled=(d.wound=="yes").values if y=="pct_growth" else (d[y.replace("_day","_ev")]==1).values
            py=yy.copy()
            if y!="pct_growth":
                placed=[]
                for q in np.argsort(x):
                    for dy in [0,0.35,-0.35,0.7,-0.7]:
                        if all(not(abs(x[q]-x[u])<0.25 and abs(yy[q]+dy-py[u])<0.3) for u in placed): py[q]=yy[q]+dy; break
                    placed.append(q)
            for xi,yi,fi,pt in zip(x,py,filled,d.thicket):
                ax.scatter(xi,yi,s=110,color=c if fi else "white",edgecolor=c,lw=1.3,zorder=3,alpha=0.95)
                ax.text(xi,yi,pt.upper(),color="white" if fi else c,ha="center",va="center",fontsize=7.5,fontweight="bold",zorder=4)
        ax.set_ylim(*ylim)
        if yt: ax.set_yticks(yt); ax.set_yticklabels([str(t) if t<16 else "not by\n15" for t in yt],color=MUTE)
        if i==3: ax.set_xlabel("SD within temperature → healthier",color=MUTE,fontsize=10)
        if j==0: ax.set_ylabel(ml,color=INK,fontsize=11,rotation=0,ha="right",va="center",labelpad=14)
for j,(y,yl,*_) in enumerate(cols): fig.text([0.27,0.585,0.865][j],0.935,yl,ha="center",fontsize=12.5,fontweight="bold",color=INK)
fig.text(0.02,0.988,"Condition against regrowth and growth, within each temperature",fontsize=16,fontweight="bold",color=INK,va="top")
fig.text(0.02,0.966,"Blue = 28 °C, orange = 31 °C. Each measure is scaled within its own temperature. Solid line = p < 0.05, dashed = not. Open circles in columns 1–2 did not reach the stage by Day 15.",fontsize=10.5,color=MUTE,va="top")
fig.text(0.02,0.006,"n = 12 wounded per temperature (columns 1–2), 24 per temperature (column 3); letter = source patch. Tanks shared; 24 tests uncorrected. Ambient corals varied little (Fv/Fm 0.64–0.71), so the 28 °C lines rest on small differences.",fontsize=9.5,color=MUTE)
fig.tight_layout(rect=(0.03,0.02,1,0.925))
fig.savefig("lth_condition_scatter_regressions_bytemp.png",dpi=180)
R=pd.DataFrame(res,columns=["predictor (within-temperature SD units)","outcome","temperature","pearson_r","p","n"]); R.to_csv("lth_condition_regressions_bytemp.csv",index=False); print(R.to_string(index=False))
print("Fv/Fm D14 range by temp:", D.groupby("treatment").fv14.agg(["min","max"]).round(3).to_dict())
plt.close(fig)

# ======================================================================
# Figure: symbionts vs day radial corallites appeared
# ======================================================================
import pandas as pd, numpy as np, matplotlib.pyplot as plt, pyreadr
from scipy import stats
B=""
rd=lambda p: pyreadr.read_r(B+p)[None]
sym=rd("data/processed/symbiont_chl_clean.rds"); ev=pd.read_csv(B+"output/tables/14_event_intervals.csv")
s15=sym[sym.biopsy_day==15].groupby("id").cells_per_cm2.mean().rename("sym")
e=ev[ev.trait=="new_corallites_on_tip"].set_index("id")[["treatment","thicket","event","event_day"]]
d=e.join(s15).dropna(); d["lx"]=np.log10(d.sym)
h=d[d.treatment=="31C"]; amb=d[d.treatment=="28C"]
thr=h[h.event==1].sym.min(); gap=np.log10(np.sqrt(thr*h[h.sym<thr].sym.max()))
t=stats.kendalltau(h.lx,np.where(h.event==1,h.event_day,16))
NY=16.25
d["y"]=np.where(d.event==1,d.event_day,NY)
d=d.sort_values("lx"); x=d.lx.values; y0=d.y.values; py=y0.copy(); placed=[]
for k in range(len(d)):
    for dy in [0,0.3,-0.3,0.6,-0.6]:
        if all(not(abs(x[k]-x[q])<0.065 and abs(y0[k]+dy-py[q])<0.27) for q in placed): py[k]=y0[k]+dy; break
    placed.append(k)
d["py"]=py
apply_figure_style(sizes=(13, 11, 11), frame="none")
AMB, HEAT, INK, MUTE, GRID = "#2F6FB0", "#D9480F", "#1F2328", "#6B7280", "#ECEEF1"
AMB_L = "#E8F0F9"
# Methods:
# 1. Wounded fragments of the main experiment, 12 per temperature; one circle each, letter = source patch.
# 2. x: symbiont density on Day 15 (cells per cm2, log scale) from each fragment's Day 15 biopsy. Blue band: range of the 12 ambient fragments.
# 3. y: first day new radial corallites were seen in daily scoring; fragments without them by Day 15 sit in the separate top row ("Not yet"). Circles that would overlap are offset vertically by up to 0.6 days.
# 4. Dashed line: midway (log scale) between the heated fragment that formed radial corallites with the fewest symbionts and the heated non-former just below it; counts are for the heated fragments on each side. Descriptive, not an estimated threshold.
# 5. Kendall's tau between symbiont density and day (fragments without radial corallites ranked last), 31 °C only, n = 12.
W_IN,H_IN=11,7.0
fig=plt.figure(figsize=(W_IN,H_IN))
ax=fig.add_axes([0.11,0.20,0.85,0.55])
xmin,xmax=np.log10(1.2e4),np.log10(2.4e6)
ax.axvspan(amb.lx.min(),amb.lx.max(),color=AMB_L,lw=0,zorder=0)
ax.axhspan(15.65,16.85,color="#F4F5F7",lw=0,zorder=0)
for y_ in [12,13,14,15]: ax.axhline(y_,color=GRID,lw=0.9,zorder=1)
ax.axvline(gap,color=HEAT,lw=1.2,ls=(0,(4,3)),zorder=1)
for _,r in d.iterrows():
    c=AMB if r.treatment=="28C" else HEAT
    ax.scatter(r.lx,r.py,s=300,color=c,edgecolor="white",lw=1.6,zorder=3)
    ax.text(r.lx,r.py,r.thicket.upper(),color="white",ha="center",va="center",fontsize=10,fontweight="bold",zorder=4)
ticks=[1e4,3e4,1e5,3e5,1e6,2e6]
ax.set_xticks(np.log10(ticks)); ax.set_xticklabels(["10,000","30,000","100,000","300,000","1 million","2 million"],color=MUTE)
ax.set_xlim(xmin,xmax); ax.set_ylim(11.4,16.9)
ax.set_yticks([12,13,14,15,NY]); ax.set_yticklabels(["Day 12","Day 13","Day 14","Day 15","Not yet"],color=MUTE)
for s in ["top","right","left"]: ax.spines[s].set_visible(False)
ax.spines["bottom"].set_visible(True); ax.spines["bottom"].set_color(MUTE)
ax.tick_params(axis="x",colors=MUTE,length=4); ax.tick_params(axis="y",length=0,pad=6)
ax.set_xlabel("Symbionts remaining on Day 15 (cells per cm², log scale)",color=MUTE,labelpad=10,fontsize=11.5)
fig.text(0.11,0.765,"First radial corallites seen  ↓",color=MUTE,fontsize=10.5,ha="right")
def zone(xc,big,small,c):
    ax.text(xc,17.75,big,ha="center",va="center",fontsize=26,fontweight="bold",color=c,clip_on=False)
    ax.text(xc,17.15,small,ha="center",va="center",fontsize=10.5,color=c,clip_on=False)
zone((xmin+gap)/2,"0 of 6","heated, fewest symbionts",HEAT)
zone((gap+amb.lx.min())/2-0.03,"4 of 6","heated, more symbionts",HEAT)
zone((amb.lx.min()+amb.lx.max())/2+0.03,"12 of 12","ambient, 28 °C",AMB)
fig.text(0.11,0.955,"Heated corals regrew only if they kept their symbionts",fontsize=17,fontweight="bold",color=INK)
fig.text(0.11,0.915,"Wounded Acropora pulchra branch tips: did new radial corallites appear by Day 15, and when?",fontsize=11.5,color=MUTE)
fig.text(0.11,0.025,f"Orange = 31 °C, blue = 28 °C (shaded band = ambient range); letter = source patch. At 31 °C, symbionts vs timing: Kendall's τ = {t.statistic:+.2f}, p = {t.pvalue:.2f} (n = 12).\n"
         "Three of the four heated corals that regrew came from patch C, which kept the most symbionts, so symbionts and source patch can't be separated. Followed to Day 15.",fontsize=9.8,color=MUTE,va="bottom")
fig.savefig("lth_symbionts_vs_radial_corallites.png",dpi=220,bbox_inches=None)
print(render_check(fig, final_width_in=W_IN, min_pt=8))
plt.close(fig)
