import matplotlib.pyplot as plt
import matplotlib as mpl

# 中文字体（Windows 下使用 Microsoft YaHei，Mac 下可改用 'Heiti TC'）
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 配色方案
colors = {
    'dark_blue': '#1F4A5C',   # 藏蓝
    'light_blue': '#6C9EBF',  # 浅蓝
    'cream': '#F4F1DE',       # 米白
    'gray': '#9E9E9E'         # 灰色
}

# 全局样式
plt.style.use('seaborn-v0_8-whitegrid')
mpl.rcParams['figure.figsize'] = (10, 6)
mpl.rcParams['font.size'] = 12
mpl.rcParams['axes.titlesize'] = 14
mpl.rcParams['axes.labelsize'] = 12
mpl.rcParams['xtick.labelsize'] = 10
mpl.rcParams['ytick.labelsize'] = 10
mpl.rcParams['legend.fontsize'] = 10
mpl.rcParams['savefig.dpi'] = 300
mpl.rcParams['savefig.bbox'] = 'tight'
import networkx as nx
import matplotlib.pyplot as plt

colors = {'dark_blue': '#1F4A5C', 'light_blue': '#6C9EBF', 'gray': '#9E9E9E'}

G = nx.Graph()
chain_masters = ['ESTUN', 'Inovance', 'LVD', 'Siasun']
for cm in chain_masters:
    G.add_node(cm, type='chain_master')
investees = {
    'ESTUN': ['ESTUN Auto', 'ESTUN Robotics', 'ESTUN Motion'],
    'Inovance': ['Inovance Powertrain', 'Inovance Cloud'],
    'LVD': ['Harmonic Drive Lab', 'LVD Mechatronics'],
    'Siasun': ['Siasun Capital', 'Siasun Digital Factory']
}
for cm, firms in investees.items():
    for f in firms:
        G.add_node(f, type='investee')
        G.add_edge(cm, f)

pos = nx.spring_layout(G, seed=42, k=2, iterations=50)
node_colors = [colors['dark_blue'] if G.nodes[n].get('type')=='chain_master' else colors['light_blue'] for n in G.nodes]
node_sizes = [1200 if G.nodes[n].get('type')=='chain_master' else 600 for n in G.nodes]

plt.figure(figsize=(12, 8))
nx.draw(G, pos, with_labels=True, node_color=node_colors, node_size=node_sizes,
        font_size=9, font_weight='bold', edge_color=colors['gray'], alpha=0.8, linewidths=0.5)
plt.title('Investment Network of Chain Leaders', fontsize=14, pad=20)
plt.tight_layout()
plt.savefig('investment_network.png', dpi=300)
plt.show()
