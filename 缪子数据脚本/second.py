#%%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
# %%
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
# %%
fig = plt.figure(figsize=(12, 5))
df_fix=df[(df['adc1'] > 400) & (df['adc2'] > 400)]
ax1 = plt.subplot(1, 2, 1)  # 1行2列，第1个
ax1.hist(df_fix['adc1'], bins=60, alpha=0.8, color='steelblue', edgecolor='black')
ax1.set_xlabel('adc1（上层信号幅度）')
ax1.set_ylabel('事件数')
ax1.set_title('上层信号幅度分布')

ax2 = plt.subplot(1, 2, 2)  # 1行2列，第2个
ax2.hist(df_fix['adc2'], bins=60, alpha=0.8, color='orange', edgecolor='black')
ax2.set_xlabel('adc2（下层信号幅度）')
ax2.set_ylabel('事件数')
ax2.set_title('下层信号幅度分布')

plt.tight_layout()  # 自动调整子图间距，防止标签重叠
plt.show()
# %%
fig = plt.figure(figsize=(14, 5))  # 宽14英寸，高5英寸

ax1 = plt.subplot(1, 2, 1)
ax1.plot(df['Time[s]'], df['Count[1]'], 'b-', linewidth=0.8)
ax1.set_xlabel('时间 / s')
ax1.set_ylabel('累积计数')
ax1.set_title('累积计数曲线')

ax2 = plt.subplot(1, 2, 2)
ax2.hist(df_fix['adc1'], bins=60, alpha=0.8, color='steelblue', edgecolor='black')
ax2.set_xlabel('adc1')
ax2.set_ylabel('事件数')
ax2.set_title('信号幅度分布')

plt.tight_layout()
plt.show()
# %%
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
# %%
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
# %%
fig = plt.figure(figsize=(14, 10))

# 左上：累积计数曲线

ax1 = plt.subplot(2, 2, 1)
ax1.plot(df['Time[s]'], df['Count[1]'], 'b-', linewidth=0.8)
ax1.set_xlabel('时间 / s')
ax1.set_ylabel('累积计数')
ax1.set_title('累积计数曲线')

# 右上：adc1 直方图

ax2 = plt.subplot(2, 2, 2)
ax2.hist(df_fix['adc1'], bins=60, alpha=0.8, color='steelblue', edgecolor='black')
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

# %%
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
# %%
