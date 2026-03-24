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

import matplotlib.pyplot as plt
import numpy as np

dark_blue = '#1F4A5C'
light_blue = '#6C9EBF'
gray = '#9E9E9E'

categories = ['Financing Cost (%)', 'Financing Amount (Billion RMB)']
chain_master = [3.5, 15.0]
sme = [6.8, 1.2]

x = np.arange(len(categories))
width = 0.35

fig, ax = plt.subplots(figsize=(9, 6))
bars1 = ax.bar(x - width/2, chain_master, width, label='Chain Leaders', color=dark_blue, edgecolor='black', linewidth=0.5)
bars2 = ax.bar(x + width/2, sme, width, label='SMEs', color=light_blue, edgecolor='black', linewidth=0.5)

for bar in bars1:
    height = bar.get_height()
    ax.annotate(f'{height}', xy=(bar.get_x() + bar.get_width()/2, height),
                xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', fontsize=10)
for bar in bars2:
    height = bar.get_height()
    ax.annotate(f'{height}', xy=(bar.get_x() + bar.get_width()/2, height),
                xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', fontsize=10)

ax.set_ylabel('Value', fontsize=12)
ax.set_title('Financing Gap: Chain Leaders vs SMEs', fontsize=14, pad=15)
ax.set_xticks(x)
ax.set_xticklabels(categories)
ax.legend(loc='upper left', frameon=True)
ax.grid(axis='y', linestyle='--', alpha=0.7, color=gray)
ax.set_axisbelow(True)

plt.tight_layout()
plt.savefig('financing_gap.png', dpi=300)
plt.show()
