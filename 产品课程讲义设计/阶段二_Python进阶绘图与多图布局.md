阶段二：Python 进阶绘图与多图布局

一、教学目标
- 知识目标：理解 subplot（子图）、twinx（双轴）、figsize（画布尺寸）等概念。
- 技能目标：能在一张图中绘制多个子图，能使用双 Y 轴展示不同量纲的数据。
- 应用目标：能独立完成"多面板缪子数据实验报告图"的制作。

二、适用对象与时长
- 适用对象：已完成阶段一学习的学员。
- 建议课时：1-2 课时（60-90 分钟）。
- 前置要求：掌握阶段一的 Pandas 基础操作与 plot() 绑图。
- 数据文件：低楼层数据SD_10S.TXT（与阶段一相同）。

三、数据准备（约 5 分钟）

以下代码是本阶段所有示例的公共前导部分，每个单元格运行前先执行这段：

#%%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 读取缪子数据
file_path = '低楼层数据SD_10S.TXT'
with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()
    columns = lines[3].strip().split(',')

df = pd.read_csv(file_path, sep=r'\s+', skiprows=5, header=None, names=columns)
df.replace(['INF', 'inf'], np.nan, inplace=True)
df.replace([np.inf, -np.inf], np.nan, inplace=True)
df.dropna(inplace=True)
df = df.astype(float)

print(f"数据形状：{df.shape[0]} 行 × {df.shape[1]} 列")
df.head()

四、多子图基础：subplot（约 20 分钟）

4.1 什么是 subplot？
- 当需要在一张图中并排展示多组数据对比时，使用 subplot 将画布分割成多个区域。
- 基本语法：plt.subplot(行数, 列数, 第几个)

4.2 示例：左右两张子图——上层 vs 下层信号幅度

#%%
fig = plt.figure(figsize=(12, 5))

ax1 = plt.subplot(1, 2, 1)  # 1行2列，第1个
ax1.hist(df['adc1'], bins=60, alpha=0.8, color='steelblue', edgecolor='black')
ax1.set_xlabel('adc1（上层信号幅度）')
ax1.set_ylabel('事件数')
ax1.set_title('上层信号幅度分布')

ax2 = plt.subplot(1, 2, 2)  # 1行2列，第2个
ax2.hist(df['adc2'], bins=60, alpha=0.8, color='orange', edgecolor='black')
ax2.set_xlabel('adc2（下层信号幅度）')
ax2.set_ylabel('事件数')
ax2.set_title('下层信号幅度分布')

plt.tight_layout()  # 自动调整子图间距，防止标签重叠
plt.show()

4.3 练习
- 将上例改为上下排列（2行1列），分别画 adc1 和 adc2 的直方图。

五、控制画布大小：figsize（约 10 分钟）

5.1 为什么要控制大小？
- 默认画布可能太小看不清，或太大超出屏幕。
- figsize 参数以英寸为单位，格式为 (宽, 高)。

5.2 示例

#%%
fig = plt.figure(figsize=(14, 5))  # 宽14英寸，高5英寸

ax1 = plt.subplot(1, 2, 1)
ax1.plot(df['Time[s]'], df['Count[1]'], 'b-', linewidth=0.8)
ax1.set_xlabel('时间 / s')
ax1.set_ylabel('累积计数')
ax1.set_title('累积计数曲线')

ax2 = plt.subplot(1, 2, 2)
ax2.hist(df['adc1'], bins=60, alpha=0.8, color='steelblue', edgecolor='black')
ax2.set_xlabel('adc1')
ax2.set_ylabel('事件数')
ax2.set_title('信号幅度分布')

plt.tight_layout()
plt.show()

六、双 Y 轴：twinx（约 20 分钟）

6.1 什么时候需要双轴？
- 当两组数据的量纲（单位）不同时，例如"累积计数（次）"和"瞬时计数率（counts/s）"不宜共用同一个 Y 轴。
- twinx() 可以让两个 Y 轴共享同一个 X 轴。

6.2 示例：累积计数 + 瞬时计数率

#%%
# 先计算瞬时计数率
counts_per_10s = []
time_centers = []
for i in range(len(df) - 1):
    t0 = df['Time[s]'].iloc[i]
    t1 = df['Time[s]'].iloc[i + 1]
    c0 = df['Count[1]'].iloc[i]
    c1 = df['Count[1]'].iloc[i + 1]
    counts_per_10s.append(c1 - c0)
    time_centers.append((t0 + t1) / 2)

fig = plt.figure(figsize=(12, 5))
ax1 = plt.subplot(1, 1, 1)
ax1.plot(df['Time[s]'], df['Count[1]'], 'b-', linewidth=0.8)
ax1.set_xlabel('时间 / s')
ax1.set_ylabel('累积计数 / 次', color='b')
ax1.tick_params(axis='y', colors='b')

ax2 = ax1.twinx()  # 共享 X 轴，右侧第二个 Y 轴
ax2.plot(time_centers, [c / 10 for c in counts_per_10s], 'r-', alpha=0.6)
ax2.set_ylabel('瞬时计数率 / counts/s', color='r')
ax2.tick_params(axis='y', colors='r')

plt.title('双 Y 轴：累积计数 vs 瞬时计数率')
plt.tight_layout()
plt.show()

物理意义：累积计数是单调递增的（左轴蓝线），而瞬时计数率围绕均值波动（右轴红线），两者量纲不同，适合用双轴展示。

6.3 三 Y 轴示例（进阶）
- 如果需要三个 Y 轴，可以将第三个轴偏移到更右侧：

#%%
fig = plt.figure(figsize=(12, 5))
ax1 = plt.subplot(1, 1, 1)
ax1.plot(df['Time[s]'], df['Count[1]'], 'b-', linewidth=0.8)
ax1.set_xlabel('时间 / s')
ax1.set_ylabel('累积计数 / 次', color='b')
ax1.tick_params(axis='y', colors='b')

ax2 = ax1.twinx()
ax2.plot(time_centers, [c / 10 for c in counts_per_10s], 'r-', alpha=0.6)
ax2.set_ylabel('计数率 / counts/s', color='r')
ax2.tick_params(axis='y', colors='r')

ax3 = ax1.twinx()
ax3.plot(df['Time[s]'], df['adc1'], 'g*', markersize=2, alpha=0.3)
ax3.spines['right'].set_position(('axes', 1.15))  # 向右偏移 15%
ax3.set_ylabel('adc1 信号幅度', color='g')
ax3.tick_params(axis='y', colors='g')

plt.title('三 Y 轴：累积计数 + 计数率 + 信号幅度')
plt.tight_layout()
plt.show()

七、2×2 网格布局（约 15 分钟）

7.1 示例：缪子数据四面板图

#%%
fig = plt.figure(figsize=(14, 10))

# 左上：累积计数曲线
ax1 = plt.subplot(2, 2, 1)
ax1.plot(df['Time[s]'], df['Count[1]'], 'b-', linewidth=0.8)
ax1.set_xlabel('时间 / s')
ax1.set_ylabel('累积计数')
ax1.set_title('累积计数曲线')

# 右上：adc1 直方图
ax2 = plt.subplot(2, 2, 2)
ax2.hist(df['adc1'], bins=60, alpha=0.8, color='steelblue', edgecolor='black')
ax2.set_xlabel('adc1')
ax2.set_ylabel('事件数')
ax2.set_title('上层信号幅度分布')

# 下方跨两列：计数率时序
ax3 = plt.subplot(2, 2, (3, 4))
ax3.plot(time_centers, [c / 10 for c in counts_per_10s], 'r-', alpha=0.7)
ax3.axhline(y=np.mean([c / 10 for c in counts_per_10s]), color='k', linestyle='--',
            label=f'平均 = {np.mean([c / 10 for c in counts_per_10s]):.3f} counts/s')
ax3.set_xlabel('时间 / s')
ax3.set_ylabel('计数率 / counts/s')
ax3.set_title('瞬时计数率（跨列子图）')
ax3.legend()
ax3.grid(True, alpha=0.3)

plt.suptitle('低楼层SD数据 · 四面板分析图', fontsize=16, y=1.01)
plt.tight_layout()
plt.show()

7.2 练习
- 设计一个 2×2 布局，分别展示：adc1 直方图、adc2 直方图、adc1 vs adc2 散点图、计数率时序图。

八、对比两个数据集：0141 vs SD（约 15 分钟）

8.1 读取 0141 数据

#%%
file_path_0141 = '低楼层数据0141_10S.TXT'
with open(file_path_0141, 'r', encoding='utf-8') as f:
    lines_0141 = f.readlines()
    columns_0141 = lines_0141[7].strip().split(',')  # 第8行是表头（索引7）

df_0141 = pd.read_csv(file_path_0141, sep=r'\s+', skiprows=9, header=None, names=columns_0141)
df_0141.replace(['INF', 'inf'], np.nan, inplace=True)
df_0141.replace([np.inf, -np.inf], np.nan, inplace=True)
df_0141.dropna(inplace=True)
df_0141 = df_0141.astype(float)

print(f"0141 数据形状：{df_0141.shape[0]} 行 × {df_0141.shape[1]} 列")

8.2 对比绘图：两张累积计数曲线叠加

#%%
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(df['Time[s]'], df['Count[1]'], 'b-', linewidth=0.8, label='SD（阈值 515/505）')
ax.plot(df_0141['Time[s]'], df_0141['Count[1]'], 'r-', linewidth=0.8, label='0141（阈值 324/327）')
ax.set_xlabel('时间 / s', fontsize=13)
ax.set_ylabel('累积符合计数 / 次', fontsize=13)
ax.set_title('两个数据集的累积计数对比', fontsize=15)
ax.legend(fontsize=12)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

讨论：两条直线的斜率为什么不同？斜率代表什么物理量？（提示：斜率 ≈ 符合计数率）

8.3 对比绘图：信号幅度分布并排

#%%
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].hist(df['adc1'], bins=60, alpha=0.7, color='steelblue', edgecolor='black', label='SD')
axes[0].hist(df_0141['adc1'], bins=60, alpha=0.7, color='red', edgecolor='black', label='0141')
axes[0].set_xlabel('adc1')
axes[0].set_ylabel('事件数')
axes[0].set_title('adc1 分布对比')
axes[0].legend()

axes[1].hist(df['adc2'], bins=60, alpha=0.7, color='orange', edgecolor='black', label='SD')
axes[1].hist(df_0141['adc2'], bins=60, alpha=0.7, color='red', edgecolor='black', label='0141')
axes[1].set_xlabel('adc2')
axes[1].set_ylabel('事件数')
axes[1].set_title('adc2 分布对比')
axes[1].legend()

plt.suptitle('SD vs 0141 信号幅度对比', fontsize=15, y=1.02)
plt.tight_layout()
plt.show()

讨论：SD 的阈值（515/505）远高于 0141（324/327），观察分布有什么不同？

九、课堂练习

练习 1：创建一个 2 行 1 列的子图，上图画 SD 的 adc1 直方图（蓝色），下图画 0141 的 adc1 直方图（红色）。
练习 2：在同一张图上用 twinx 画 SD 的"累积计数"（左轴）和"计数率"（右轴），用不同颜色区分。
练习 3：读取"低楼层数据SD.TXT"（完整逐事件数据），筛选 adc1 > 550 的事件，画出其 adc1 直方图。

十、常见问题与排错

| 问题 | 原因 | 解决方法 |
|------|------|----------|
| 子图标签重叠 | 子图间距不够 | 添加 plt.tight_layout() |
| 双轴刻度颜色没变 | 忘记设置 tick_params | ax.tick_params(axis="y", colors="颜色") |
| 第三轴标签看不见 | 与第二轴重叠 | 用 spines["right"].set_position 偏移 |
| figsize 不生效 | 放在 plot() 之后 | 必须在 plt.figure(figsize=...) 中设置 |
| 读取 0141 报错 | skiprows 不对 | 0141 有经纬度，skiprows=9；SD 无经纬度，skiprows=5 |

十一、课后作业
1. 用 2×2 子图布局，分别展示 SD 数据的：累积计数、adc1 分布、adc2 分布、计数率时序。
2. 设计一个双 Y 轴图，左轴画 SD 的累积计数，右轴画 SD 的瞬时计数率。
3. 将 SD 和 0141 的 adc1 分布画在同一张直方图上（用 alpha 半透明叠加），对比两者的峰位差异。
