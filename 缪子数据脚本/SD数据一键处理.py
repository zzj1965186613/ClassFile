#%%
"""
SD 数据一键处理脚本
使用方法：将本脚本和"低楼层数据SD_10S.TXT"放在同一文件夹，直接运行即可。
数据来源：示例数据/低楼层数据SD_10S.TXT
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import poisson, norm, expon

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# ==========================================
# 1. 数据读取与清洗
# ==========================================
file_path = '低楼层数据SD_10S.TXT'

# 提取第 4 行表头（按逗号分隔）
with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()
    columns = lines[3].strip().split(',')  # 第4行是表头（索引3）

# 跳过前 5 行（2行元数据 + 2行##分隔线 + 1行表头 = 5行），从第6行开始读数据
df = pd.read_csv(file_path, sep=r'\s+', skiprows=5, header=None, names=columns)

# 清洗 INF 和 NaN
df.replace(['INF', 'inf'], np.nan, inplace=True)
df.replace([np.inf, -np.inf], np.nan, inplace=True)
df.dropna(inplace=True)
df = df.astype(float)

print("=" * 50)
print(f"硬件阈值：SIGNAL_THRESHOLD1 = 515, SIGNAL_THRESHOLD2 = 505")
print(f"数据形状：{df.shape[0]} 行 × {df.shape[1]} 列")
print("=" * 50)
df.head(10)

#%%
# ==========================================
# 2. 累积计数曲线（验证探测器稳定性）
# ==========================================
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(df['Time[s]'], df['Count[1]'], 'b-', linewidth=0.8)
ax.set_xlabel('时间 / s', fontsize=13)
ax.set_ylabel('累积符合计数 / 次', fontsize=13)
ax.set_title('探测器稳定性：累积计数 vs 时间', fontsize=15)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

#%%
# ==========================================
# 3. 符合筛选：单层 vs 符合
# ==========================================
t1 = 515  # 上层硬件阈值
t2 = 505  # 下层硬件阈值

single_A = df[df['adc1'] > t1]
single_B = df[df['adc2'] > t2]
coinc = df[(df['adc1'] > t1) & (df['adc2'] > t2)]

print(f"单层A触发（adc1 > {t1}）：{len(single_A)} 次")
print(f"单层B触发（adc2 > {t2}）：{len(single_B)} 次")
print(f"符合事件（双层同时）：{len(coinc)} 次")
print(f"符合率：{len(coinc) / len(df) * 100:.1f}%")

# 三面板能谱对比
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
axes[0].hist(single_A['adc1'], bins=60, alpha=0.8, color='steelblue', edgecolor='black')
axes[0].set_title(f'单层A 能谱 (adc1>{t1})')
axes[0].set_xlabel('adc1')
axes[0].set_ylabel('事件数')

axes[1].hist(single_B['adc2'], bins=60, alpha=0.8, color='orange', edgecolor='black')
axes[1].set_title(f'单层B 能谱 (adc2>{t2})')
axes[1].set_xlabel('adc2')

axes[2].hist(coinc['adc1'], bins=60, alpha=0.8, color='green', edgecolor='black')
axes[2].set_title('符合事件 adc1 能谱')
axes[2].set_xlabel('adc1')

plt.suptitle('单层 vs 符合能谱对比', fontsize=15, y=1.02)
plt.tight_layout()
plt.show()

#%%
# ==========================================
# 4. 缪子能谱（MIP 峰识别）
# ==========================================
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].hist(coinc['adc1'], bins=60, alpha=0.8, color='steelblue', edgecolor='black')
mip1 = coinc['adc1'].median()
axes[0].axvline(x=mip1, color='red', linestyle='--', linewidth=2, label=f'中位数 = {mip1:.0f}')
axes[0].set_title('adc1 能谱（上层，符合事件）')
axes[0].set_xlabel('adc1')
axes[0].set_ylabel('事件数')
axes[0].legend(fontsize=12)

axes[1].hist(coinc['adc2'], bins=60, alpha=0.8, color='orange', edgecolor='black')
mip2 = coinc['adc2'].median()
axes[1].axvline(x=mip2, color='red', linestyle='--', linewidth=2, label=f'中位数 = {mip2:.0f}')
axes[1].set_title('adc2 能谱（下层，符合事件）')
axes[1].set_xlabel('adc2')
axes[1].legend(fontsize=12)

plt.suptitle('缪子 MIP 能谱', fontsize=15, y=1.02)
plt.tight_layout()
plt.show()

#%%
# ==========================================
# 5. 计数率时序与统计分布
# ==========================================
# 用原始逐事件数据做统计（需要读取完整数据而非 10S 聚合版）
# 这里用 10S 版本的 Count 做近似分析
counts_per_10s = []
time_centers = []
for i in range(len(df) - 1):
    t0 = df['Time[s]'].iloc[i]
    t1_row = df['Time[s]'].iloc[i + 1]
    c0 = df['Count[1]'].iloc[i]
    c1 = df['Count[1]'].iloc[i + 1]
    counts_per_10s.append(c1 - c0)
    time_centers.append((t0 + t1_row) / 2)

counts_per_10s = np.array(counts_per_10s)
mu = counts_per_10s.mean()
sigma = counts_per_10s.std()

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# 计数率时序
axes[0].plot(time_centers, counts_per_10s / 10, 'b-', alpha=0.7)
axes[0].axhline(y=mu / 10, color='r', linestyle='--', label=f'平均 = {mu/10:.3f} counts/s')
axes[0].set_xlabel('时间 / s')
axes[0].set_ylabel('瞬时计数率 / counts/s')
axes[0].set_title('计数率随时间变化')
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# 计数分布 + 泊松/高斯拟合
axes[1].hist(counts_per_10s, bins=20, density=True, alpha=0.7, color='steelblue',
             edgecolor='black', label='实验数据')
x = np.arange(max(0, int(mu - 4 * sigma)), int(mu + 4 * sigma) + 1)
axes[1].plot(x, poisson.pmf(x, mu), 'r-o', ms=4, label=f'泊松 (μ={mu:.1f})')
gx = np.linspace(mu - 4 * sigma, mu + 4 * sigma, 200)
axes[1].plot(gx, norm.pdf(gx, mu, sigma), 'g--', lw=2, label=f'高斯 (σ={sigma:.1f})')
axes[1].set_xlabel('每 10s 计数')
axes[1].set_ylabel('概率密度')
axes[1].set_title('计数统计分布')
axes[1].legend(fontsize=10)

plt.tight_layout()
plt.show()

print(f"\n统计结果：每 10 秒平均计数 = {mu:.1f} ± {sigma:.1f}")
print(f"平均计数率 = {mu/10:.3f} counts/s")
