import numpy as np
import matplotlib.pyplot as plt

# ==================== 仿真模型 ====================
def simulate(has_leader, n_firms=50, steps=50):
    """
    模拟中小企业群体的演化
    has_leader: True/False 是否有链主协同
    n_firms: 企业数量
    steps: 时间步数
    返回：存活数量列表，平均技术水平列表
    """
    # 初始化
    tech = np.random.uniform(0.2, 0.8, n_firms)   # 技术水平
    cash = np.full(n_firms, 100.0)                # 现金（百万元）
    alive = np.ones(n_firms, dtype=bool)          # 存活状态

    alive_history = []
    tech_history = []

    for _ in range(steps):
        for i in range(n_firms):
            if not alive[i]:
                continue

            # 1. 研发投资
            rnd = np.random.uniform(0, 0.2) * cash[i]
            cash[i] -= rnd

            # 2. 技术成功概率
            base = 0.3
            if has_leader:
                success_prob = base + tech[i] * 0.5   # 有链主，溢出强
            else:
                success_prob = base + tech[i] * 0.3   # 无链主

            # 3. 技术升级
            if np.random.random() < success_prob:
                tech[i] += np.random.uniform(0.05, 0.15)
                tech[i] = min(tech[i], 1.0)

            # 4. 收入
            revenue = tech[i] * np.random.uniform(10, 30)
            cash[i] += revenue

            # 5. 破产判断
            if cash[i] < 0:
                alive[i] = False

        # 记录宏观指标
        alive_history.append(np.sum(alive))
        avg_tech = np.mean(tech[alive]) if np.any(alive) else 0
        tech_history.append(avg_tech)

    return alive_history, tech_history

# ==================== 运行两种情景 ====================
alive_with, tech_with = simulate(has_leader=True)
alive_without, tech_without = simulate(has_leader=False)

# ==================== 绘制对比图 ====================
colors = {'dark_blue': '#1F4A5C', 'light_blue': '#6C9EBF', 'gray': '#9E9E9E'}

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

print("仿真完成，图片已保存为 simulation_comparison.png")
