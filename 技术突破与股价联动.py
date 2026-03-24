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
import matplotlib.pyplot as plt

colors = {'dark_blue': '#1F4A5C', 'light_blue': '#6C9EBF', 'gray': '#9E9E9E'}

dates = pd.date_range('2020-01-01', periods=6, freq='YE')
tech_milestones = [0.5, 0.6, 0.7, 0.85, 0.9, 1.0]
stock_price = [20, 25, 28, 40, 55, 70]

fig, ax1 = plt.subplots(figsize=(10, 6))
ax1.plot(dates, tech_milestones, color=colors['dark_blue'], marker='o', linewidth=2, label='Tech Breakthrough Index')
ax1.set_xlabel('Year')
ax1.set_ylabel('Tech Index', color=colors['dark_blue'])
ax1.tick_params(axis='y', labelcolor=colors['dark_blue'])
ax1.legend(loc='upper left')

ax2 = ax1.twinx()
ax2.plot(dates, stock_price, color=colors['light_blue'], marker='s', linestyle='--', linewidth=2, label='Stock Price (RMB)')
ax2.set_ylabel('Stock Price', color=colors['light_blue'])
ax2.tick_params(axis='y', labelcolor=colors['light_blue'])
ax2.legend(loc='upper right')

plt.title('Tech Breakthrough vs Stock Price (Case: LVD)', fontsize=14)
plt.tight_layout()
plt.savefig('tech_stock_link.png', dpi=300)
plt.show()
