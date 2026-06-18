#%%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

file_path = '低楼层数据SD_10S.TXT'

# 步骤 1：提取第 4 行的表头（按逗号分隔）

with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()
    columns = lines[3].strip().split(',')  # 索引 3 = 第 4 行

# 步骤 2：跳过前 5 行，读取数据，手动赋上表头

df = pd.read_csv(file_path, sep=r'\s+', skiprows=5, header=None, names=columns)
df
#%%
# 步骤 3：清洗 INF 和 NaN

df.replace(['INF', 'inf'], np.nan, inplace=True)
df.replace([np.inf, -np.inf], np.nan, inplace=True)
df.dropna(inplace=True)
df = df.astype(float)

# 查看数据
print("数据形状（行, 列）：", df.shape)
print("\n前 5 行：")
df.head()
# %%
print("所有列名：", df.columns.tolist())
print("\n数据类型：")
print(df.dtypes)
# %%
df.describe()
# %%
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(df['Time[s]'], df['Count[1]'], 'b-', linewidth=0.8)
ax.set_xlabel('时间 / s', fontsize=13)
ax.set_ylabel('累积符合计数 / 次', fontsize=13)
ax.set_title('探测器稳定性：累积计数 vs 时间', fontsize=15)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
# %%
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].hist(df['adc1'], bins=60, alpha=0.8, color='steelblue', edgecolor='black')
axes[0].set_title('上层信号幅度分布 (adc1)')
axes[0].set_xlabel('adc1')
axes[0].set_ylabel('事件数')

axes[1].hist(df['adc2'], bins=60, alpha=0.8, color='orange', edgecolor='black')
axes[1].set_title('下层信号幅度分布 (adc2)')
axes[1].set_xlabel('adc2')

plt.tight_layout()
plt.show()
# %%
df_filtered = df[(df['adc1'] > 400) & (df['adc2'] > 400)]
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
axes[0].hist(df_filtered['adc1'], bins=60, alpha=0.8, color='steelblue', edgecolor='black')
axes[0].set_title('上层信号幅度分布 (adc1)')
axes[0].set_xlabel('adc1')
axes[0].set_ylabel('事件数')
axes[1].hist(df_filtered['adc2'], bins=60, alpha=0.8, color='orange', edgecolor='black')
axes[1].set_title('下层信号幅度分布 (adc2)')
axes[1].set_xlabel('adc2')
plt.tight_layout()
plt.show()
# %%
# 从 10S 聚合数据中提取瞬时计数率

counts_per_10s = []
time_centers = []
for i in range(len(df) - 1):
    t0 = df['Time[s]'].iloc[i]
    t1 = df['Time[s]'].iloc[i + 1]
    c0 = df['Count[1]'].iloc[i]
    c1 = df['Count[1]'].iloc[i + 1]
    counts_per_10s.append(c1 - c0)
    time_centers.append((t0 + t1) / 2)

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(time_centers, [c / 10 for c in counts_per_10s], 'b-', alpha=0.7)
ax.set_xlabel('时间 / s')
ax.set_ylabel('计数率 / counts/s')
ax.set_title('瞬时计数率随时间变化')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
# %%
