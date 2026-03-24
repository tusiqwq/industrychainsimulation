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
import plotly.graph_objects as go

dark_blue = 'rgba(31, 74, 92, 0.7)'
light_blue = 'rgba(108, 158, 191, 0.7)'
cream = 'rgba(244, 241, 222, 0.7)'
gray = 'rgba(158, 158, 158, 0.7)'

labels = ['National Fund', 'Chain Leader', 'SMEs', 'Financial Market', 'Tech Spillover', 'Order Flow']
source = [0, 1, 2, 1, 2, 3]
target = [1, 2, 3, 2, 1, 4]
value = [100, 80, 60, 30, 40, 70]

color_link = [dark_blue, light_blue, cream, light_blue, cream, dark_blue]

fig = go.Figure(data=[go.Sankey(
    node=dict(
        pad=15,
        thickness=20,
        line=dict(color='black', width=0.5),
        label=labels,
        color=dark_blue
    ),
    link=dict(
        source=source,
        target=target,
        value=value,
        color=color_link
    )
)])

fig.update_layout(title_text="Tripartite Synergy: Capital / Technology / Order Flow", font_size=12)
fig.write_html("sankey_flow.html")
fig.show()
