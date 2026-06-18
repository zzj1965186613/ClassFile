阶段一：Python 环境搭建与基础数据处理

一、教学目标
- 知识目标：了解 Python 在科学数据处理中的作用，理解表格数据的基本概念。
- 技能目标：完成 Python 安装、VS Code 配置、核心库安装；能用 Pandas 读取缪子探测器数据并做基础清洗与绘图。
- 应用目标：能独立完成一次"读取缪子数据 → 清洗异常 → 绘图展示"的完整流程。

二、适用对象与时长
- 适用对象：零 Python 基础的高中生/本科生/教师。
- 建议课时：2 课时（90-120 分钟）。
- 前置要求：有基本电脑操作能力即可，无需编程经验。

三、Python 下载与安装（约 20 分钟）

3.1 下载 Python
- 访问官网：https://www.python.org/downloads/
- 点击"Download Python 3.x.x"按钮，下载最新稳定版安装包。
- 注意：安装时务必勾选"Add Python to PATH"。

3.2 安装步骤
1) 双击下载的安装包。
2) 勾选底部的"Add python.exe to PATH"（非常重要！）。
3) 点击"Install Now"，等待安装完成。
4) 验证安装：打开命令提示符（Win+R 输入 cmd 回车），输入：
   python --version
   如果显示"Python 3.x.x"，说明安装成功。

3.3 安装 VS Code 编辑器
- 访问：https://code.visualstudio.com/
- 下载并安装 VS Code。
- 打开 VS Code，点击左侧扩展图标（Ctrl+Shift+X），搜索并安装"Python"扩展（Microsoft 提供）。

四、安装 Python 科学计算库（约 10 分钟）

4.1 打开命令提示符（cmd），执行：
   pip install pandas numpy matplotlib scipy

4.2 各库的作用：
   - pandas：表格数据读取、清洗、筛选、统计（Python 版 Excel）。
   - numpy：数值计算，提供数组运算和数学函数。
   - matplotlib：绑图库，画折线图、散点图、直方图等。
   - scipy：科学计算库，提供统计分布拟合等功能。

4.3 验证安装：
   python -c "import pandas; import numpy; import matplotlib; import scipy; print('全部安装成功')"

五、第一个 Python 脚本：读取缪子探测器数据（约 20 分钟）

5.1 数据文件说明
- 本课程使用缪子探测器采集的真实实验数据。
- 文件：低楼层数据SD_10S.TXT（存放在"示例数据"文件夹中）。
- 文件结构：
  - 第 1-2 行：元数据（硬件阈值等）
  - 第 3 行：########...（分隔线）
  - 第 4 行：表头（逗号分隔的列名，如 Time[s],Count[1],adc1,adc2 等）
  - 第 5 行：########...（分隔线）
  - 第 6 行起：真正的数据行（空格分隔）

5.2 创建第一个脚本

- 在 VS Code 中新建文件，保存为 my_first_muon.py。
- 输入以下代码（注意：#%% 是 VS Code 的单元格标记，可以逐段运行，按Shift+Enter）：

#%%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#%%

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

file_path = '低楼层数据SD_10S.TXT'

步骤 1：提取第 4 行的表头（按逗号分隔）

with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()
    columns = lines[3].strip().split(',')  # 索引 3 = 第 4 行

步骤 2：跳过前 5 行，读取数据，手动赋上表头

df = pd.read_csv(file_path, sep=r'\s+', skiprows=5, header=None, names=columns)

df

#%%

![image-20260618161329670](C:\Users\曾忠杰\AppData\Roaming\Typora\typora-user-images\image-20260618161329670.png)

步骤 3：清洗 INF 和 NaN

df.replace(['INF', 'inf'], np.nan, inplace=True)
df.replace([np.inf, -np.inf], np.nan, inplace=True)
df.dropna(inplace=True)
df = df.astype(float)

查看数据

print("数据形状（行, 列）：", df.shape)
print("\n前 5 行：")
df.head()

5.3 运行脚本

- 在 VS Code 中，光标放在第一个 #%% 单元格内，按 Shift+Enter 运行当前单元格。
- 观察输出：数据有多少行多少列？列名是什么？

六、数据探查：了解缪子数据长什么样（约 15 分钟）

6.1 查看列名和数据类型
#%%
print("所有列名：", df.columns.tolist())
print("\n数据类型：")
print(df.dtypes)

6.2 查看统计摘要
#%%
df.describe()

6.3 按列名读取数据
#%%

读取时间列

df['Time[s]']

读取累积计数列

df['Count[1]']

读取上层信号幅度

df['adc1']

读取下层信号幅度

df['adc2']

6.4 按条件筛选数据
#%%

# 筛选 adc1 大于 550 的所有行（高信号幅度事件）
df[df['adc1'] > 550]

# 筛选累积计数前 100 次的数据
df[df['Count[1]'] <= 100]

七、基础绘图：画出缪子数据（约 20 分钟）

7.1 累积计数曲线
#%%
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(df['Time[s]'], df['Count[1]'], 'b-', linewidth=0.8)
ax.set_xlabel('时间 / s', fontsize=13)
ax.set_ylabel('累积符合计数 / 次', fontsize=13)
ax.set_title('探测器稳定性：累积计数 vs 时间', fontsize=15)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

物理预期：宇宙线到达是随机且恒定的，累积计数应呈直线递增。如果出现弯折，说明设备可能断电或漂移。

7.2 信号幅度分布直方图
#%%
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

#%%

对数据进行优化，去除0-400的数据，仅保留400以上的数据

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

![image-20260618164821896](C:\Users\曾忠杰\AppData\Roaming\Typora\typora-user-images\image-20260618164821896.png)

7.3 计数率随时间变化
#%%

从 10S 聚合数据中提取瞬时计数率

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

八、课堂练习（约 15 分钟）

练习 1：数据筛选
- 从缪子数据中筛选出 adc1 大于 580 的所有事件，统计有多少次。

练习 2：画图练习
- 画出 adc1 和 adc2 的散点图（adc1 为 X 轴，adc2 为 Y 轴），观察两者是否相关。

练习 3：改参数
- 将直方图的 bins 改为 30 和 100，观察图形细节有什么变化。

九、常见问题与排错

| 问题 | 原因 | 解决方法 |
|------|------|----------|
| ModuleNotFoundError | 库未安装 | 在 cmd 中执行 pip install pandas numpy matplotlib scipy |
| FileNotFoundError | 文件路径不对 | 确保 .TXT 文件和 .py 文件在同一文件夹 |
| 中文显示为方框 | 缺少中文字体 | 确认 plt.rcParams 设置了 SimHei |
| 数据全是 NaN | 表头跳行数不对 | 用文本编辑器打开 .TXT 确认实际表头行数 |
| KeyError: 'Time[s]' | 列名不匹配 | 检查 columns 是否正确提取 |

十、课后作业
1. 用自己的语言写一份"Python 环境搭建笔记"，记录安装过程中遇到的问题和解决方法。
2. 用 Pandas 读取"低楼层数据SD_10S.TXT"，画出累积计数曲线和 adc1 直方图。
3. 思考：为什么 adc1 和 adc2 的分布形态相似？（提示：缪子同时穿过上下两层）
4. 【预告】下一阶段将学习 subplot 多子图和双 Y 轴，为对比不同数据集做准备。
