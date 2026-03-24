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
import numpy as np
import matplotlib.pyplot as plt

colors = {'dark_blue': '#1F4A5C', 'light_blue': '#6C9EBF', 'gray': '#9E9E9E'}

def simulate(has_leader, n_firms=50, steps=50):
    tech_level = np.random.uniform(0.2, 0.8, n_firms)
    cash = np.full(n_firms, 100.0)
    alive = np.ones(n_firms, dtype=bool)
    alive_history, tech_history = [], []
    for _ in range(steps):
        for i in range(n_firms):
            if not alive[i]:
                continue
            rnd = np.random.uniform(0, 0.2) * cash[i]
            cash[i] -= rnd
            base_success = 0.3
            if has_leader:
                success_prob = base_success + tech_level[i] * 0.5
            else:
                success_prob = base_success + tech_level[i] * 0.3
            if np.random.random() < success_prob:
                tech_level[i] += np.random.uniform(0.05, 0.15)
                tech_level[i] = min(tech_level[i], 1.0)
            revenue = tech_level[i] * np.random.uniform(10, 30)
            cash[i] += revenue
            if cash[i] < 0:
                alive[i] = False
        alive_history.append(np.sum(alive))
        tech_history.append(np.mean(tech_level[alive]) if np.any(alive) else 0)
    return alive_history, tech_history

alive_with, tech_with = simulate(has_leader=True)
alive_without, tech_without = simulate(has_leader=False)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
ax1.plot(alive_with, label='With Chain Leader', color=colors['dark_blue'], linewidth=2)
ax1.plot(alive_without, label='Without Chain Leader', color=colors['light_blue'], linewidth=2)
ax1.set_title('Number of Surviving SMEs')
ax1.set_xlabel('Time Step')
ax1.set_ylabel('Surviving Firms')
ax1.legend()
ax1.grid(True, linestyle='--', alpha=0.6, color=colors['gray'])

ax2.plot(tech_with, label='With Chain Leader', color=colors['dark_blue'], linewidth=2)
ax2.plot(tech_without, label='Without Chain Leader', color=colors['light_blue'], linewidth=2)
ax2.set_title('Average Technology Level of SMEs')
ax2.set_xlabel('Time Step')
ax2.set_ylabel('Technology Level')
ax2.legend()
ax2.grid(True, linestyle='--', alpha=0.6, color=colors['gray'])

plt.tight_layout()
plt.savefig('simulation_comparison.png', dpi=300)
plt.show()
