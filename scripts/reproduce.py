"""Reproduce the portfolio figures and summary. Run from repository root.
Dependencies: numpy, openpyxl, scipy, networkx, matplotlib.
"""
from pathlib import Path
import os,csv
import numpy as np
import networkx as nx
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from openpyxl import load_workbook
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
ROOT=Path(__file__).resolve().parents[1]
DATA=Path(os.environ.get('HUAWEI_DATA_DIR',ROOT/'data/raw'))
P=['Facebook','Twitter','Instagram']; C=['#3B6C9E','#087E82','#AA5785']; N='#142C42'; T='#087E82'; M='#526678'; B='#F5F8FA'
for d in ['results','visualizations']: (ROOT/d).mkdir(exist_ok=True)
def read_matrix(p):
    wb=load_workbook(p,read_only=True,data_only=True)
    try: rows=list(wb.worksheets[0].values)
    finally: wb.close()
    cols=[str(x).strip() for x in rows[0][1:]]; names=[str(r[0]).strip() for r in rows[1:]]
    assert len(rows)==1001 and all(len(r)==1001 for r in rows)
    assert len(set(cols))==len(set(names))==1000 and set(cols)==set(names)
    a=np.asarray([r[1:] for r in rows[1:]],dtype=float)[:,[cols.index(n) for n in names]]
    assert np.isin(a,[0,1]).all() and not np.diag(a).any() and np.array_equal(a,a.T)
    return a

def save(name,rows):
    with open(ROOT/'results'/name,'w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def main():
    summary=[]; sizes=[]; stability=[]; degrees=[]; graphs=[]
    for i,p in enumerate(P):
        a=read_matrix(DATA/f'{p}_Data.xlsx')
        g=nx.from_numpy_array(a.astype(np.uint8)); n=len(g); m=g.number_of_edges()
        parts=[nx.community.louvain_communities(g,seed=s) for s in [123,124,125]]
        q=[nx.community.modularity(g,c) for c in parts]; part=parts[0]
        mem={node:j for j,c in enumerate(part) for node in c}; d=a.sum(axis=1)
        distances=shortest_path(csr_matrix(a),directed=False,unweighted=True); np.fill_diagonal(distances,np.inf)
        harmonic=(1/distances).sum(axis=1)/(n-1)
        summary.append(dict(platform=p,nodes=n,unique_edges=m,original_directed_arcs=2*m,density=m/(n*(n-1)/2),mean_degree=float(d.mean()),components=nx.number_connected_components(g),isolates=nx.number_of_isolates(g),communities=len(part),modularity=q[0],symmetric=True))
        for rank,c in enumerate(sorted(part,key=len,reverse=True),1): sizes.append(dict(platform=p,community_size_rank=rank,nodes=len(c)))
        for s,pt,v in zip([123,124,125],parts,q): stability.append(dict(platform=p,seed=s,communities=len(pt),modularity=v))
        degrees.append(dict(platform=p,min_degree=int(d.min()),median_degree=float(np.median(d)),max_degree=int(d.max()),mean_normalized_harmonic=float(harmonic.mean())))
        graphs.append((g,mem)); print(summary[-1],flush=True)
    save('network_summary.csv',summary); save('community_sizes.csv',sizes); save('louvain_seed_check.csv',stability); save('centrality_summary.csv',degrees)
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':N,'axes.labelcolor':N,'xtick.color':M,'ytick.color':M})
    fig,axs=plt.subplots(1,2,figsize=(11,4.7)); fig.subplots_adjust(left=.16,right=.94,bottom=.18,top=.75,wspace=.55)
    fig.text(.055,.91,'Connectivity and community separation',fontsize=20,fontweight='bold'); fig.text(.055,.83,'Full networks · 1,000 nodes per platform · Louvain seed 123',fontsize=11,color=M)
    def bars(ax,key,title,lim,fmt,axis=True):
        v=[r[key]*(100 if key=='density' else 1) for r in summary]; ax.barh(range(3),v,color=C,height=.52); ax.set_yticks(range(3),P); ax.invert_yaxis(); ax.set_xlim(0,max(lim,max(v)*1.3)); ax.set_title(title,loc='left',fontweight='bold',fontsize=14,pad=10); ax.spines[['top','right','left']].set_visible(False); ax.tick_params(axis='y',length=0)
        if axis: ax.grid(axis='x',alpha=.15); ax.set_axisbelow(True)
        else: ax.set_xticks([]); ax.spines['bottom'].set_visible(False)
        for j,x in enumerate(v): ax.text(x+ax.get_xlim()[1]*.025,j,fmt(x),va='center',fontsize=11,fontweight='bold')
    bars(axs[0],'density','Network density (%)',60,lambda x:f'{x:.2f}%'); bars(axs[1],'modularity','Louvain modularity',.35,lambda x:f'{x:.3f}')
    fig.text(.055,.055,'Source: Huawei Social Network Data (Kaggle); symmetric binary matrices, undirected analysis.',fontsize=9,color=M); fig.savefig(ROOT/'visualizations'/'density_modularity.png',dpi=180); plt.close(fig)
    fig,axs=plt.subplots(1,3,figsize=(12,5)); fig.subplots_adjust(left=.035,right=.965,top=.74,bottom=.17,wspace=.15)
    fig.text(.04,.91,'Three networks, three connectivity patterns',fontsize=21,fontweight='bold'); fig.text(.04,.83,'100 randomly sampled nodes per platform · colors use full-network communities',fontsize=11,color=M)
    for i,(ax,(g,mem),p) in enumerate(zip(axs,graphs,P)):
        sample=np.random.default_rng(2026+i).choice(len(g),100,replace=False).tolist(); sub=g.subgraph(sample).copy(); pos=nx.spring_layout(sub,seed=2026,k=.16,iterations=100)
        ax.add_collection(LineCollection([(pos[u],pos[v]) for u,v in sub.edges()],colors='#546C80',linewidths=.5,alpha=.12 if i==1 else .27))
        xy=np.array([pos[n] for n in sub]); ax.scatter(xy[:,0],xy[:,1],c=[mem[n] for n in sub],cmap='tab20',s=24,edgecolors='white',linewidths=.25,zorder=3); ax.autoscale(); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(p,fontsize=15,fontweight='bold',color=C[i],pad=10); ax.text(.5,-.05,f'{sub.number_of_edges():,} sample edges',transform=ax.transAxes,ha='center',color=M,fontsize=10)
    fig.text(.04,.055,'Induced samples; missing links to unsampled nodes do not imply isolation in the full network.',fontsize=9,color=M); fig.savefig(ROOT/'visualizations'/'network_comparison.png',dpi=180); plt.close(fig)
    fig=plt.figure(figsize=(8,10),facecolor=B)
    fig.text(.075,.95,'DATA ANALYTICS PORTFOLIO   /   PROJECT 01',fontsize=11,color=T,fontweight='bold'); fig.text(.075,.90,'More connections.\nStronger communities?',fontsize=29,weight='bold',va='top',linespacing=1.15); fig.text(.075,.77,'Huawei social network dataset  ·  R + Python',fontsize=12,color=M)
    fig.text(.075,.70,'305,401',fontsize=30,fontweight='bold'); fig.text(.075,.67,'Unique connections',fontsize=11,color=M); fig.text(.57,.70,'3,000',fontsize=30,fontweight='bold'); fig.text(.57,.67,'Platform-level nodes',fontsize=11,color=M)
    for rect,key,title,lim,fmt in [([.23,.43,.65,.16],'density','Network density',60,lambda x:f'{x:.2f}%'),([.23,.19,.65,.16],'modularity','Community modularity',.35,lambda x:f'{x:.3f}')]: bars(fig.add_axes(rect,facecolor=B),key,title,lim,fmt,False)
    fig.text(.075,.115,'Twitter is densest; Instagram has the highest modularity.',fontsize=12,weight='bold'); fig.text(.075,.075,'Kaggle dataset only · Full networks · Seeded Louvain (NetworkX)',fontsize=9,color=M); fig.text(.075,.035,'HTET KHAING LIN   /   NETWORK ANALYTICS',fontsize=10,color=T,weight='bold'); fig.savefig(ROOT/'visualizations'/'linkedin_infographic.png',dpi=135,facecolor=B); plt.close(fig)
if __name__=='__main__': main()
