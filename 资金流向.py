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
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 配色
colors = {'dark_blue': '#1F4A5C', 'light_blue': '#6C9EBF', 'cream': '#F4F1DE', 'gray': '#9E9E9E'}

# 模拟数据
years = [2021, 2022, 2023, 2024, 2025]
sectors = ['Consumer Internet', 'Semiconductor', 'New Energy', 'Robotics', 'AI']
np.random.seed(42)
data = []
for y in years:
    for s in sectors:
        if s in ['Semiconductor', 'New Energy', 'Robotics', 'AI']:
            val = np.random.uniform(200, 800) * (1 + 0.2*(y-2021))
        else:
            val = np.random.uniform(300, 600) * (1 - 0.05*(y-2021))
        data.append([y, s, val])

df = pd.DataFrame(data, columns=['Year', 'Sector', 'Amount'])
pivot = df.pivot(index='Sector', columns='Year', values='Amount')

# 绘图
fig, ax = plt.subplots(figsize=(10, 6))
sns.heatmap(pivot, annot=True, fmt='.0f', cmap='Blues', linewidths=0.5,
            cbar_kws={'label': 'Investment (Billion RMB)'}, ax=ax)
ax.set_title('VC Investment by Sector (2021-2025)', fontsize=14, pad=15)
plt.tight_layout()
plt.savefig('heatmap_capital.png', dpi=300)
plt.show()
