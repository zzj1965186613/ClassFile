阶段六：能谱分析与 MIP 峰识别

一、教学目标
- 知识目标：理解缪子能谱的物理特征（朗道分布/MIP 峰），理解能量损失的物理过程。
- 技能目标：能用 Python 绘制能谱直方图，识别 MIP 峰位，理解能谱形态。
- 应用目标：获得一份"缪子能谱图"并理解其物理含义。

二、适用对象与时长
- 适用对象：已完成阶段五的学员。
- 建议课时：2 课时（90 分钟）。

三、缪子与物质的相互作用（约 15 分钟）

3.1 电离能量损失
- 缪子穿过物质时，主要通过电离作用损失能量（-dE/dx）。
- 对于高能缪子（~GeV），在塑料闪烁体中的能量损失约为 2 MeV/cm。

3.2 最小电离粒子（MIP）
- 当缪子能量远高于其静止质量时，能量损失率达到最小值，称为"最小电离粒子"（Minimum Ionizing Particle, MIP）。
- MIP 在塑料闪烁体中产生的信号幅度是相对稳定的，形成能谱中的"特征峰"。

3.3 朗道涨落
- 由于缪子在薄层物质中的能量损失存在统计涨落，实际测量的能谱呈不对称分布：峰位附近陡峭上升，右侧有长长的尾巴。
- 这种分布称为"朗道分布"或其近似形式"Moyal 分布"。

四、实验步骤：绘制缪子能谱（约 30 分钟）

4.1 读取数据并做符合筛选

import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from muon_utils import load_muon_data, filter_coincidence
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

DATA_FILE = os.path.join(os.path.dirname(__file__), '..', '示例数据', '低楼层数据0141.TXT')
data, thresholds = load_muon_data(DATA_FILE)
t1, t2 = thresholds['threshold1'], thresholds['threshold2']
coinc, _, _ = filter_coincidence(data, t1, t2)

print(f"符合事件数：{len(coinc)}")

4.2 绘制 adc1 能谱直方图

fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(coinc['adc1'], bins=80, alpha=0.8, color='steelblue', edgecolor='black')
ax.set_xlabel('adc1（通道值）', fontsize=14)
ax.set_ylabel('事件数', fontsize=14)
ax.set_title('缪子能谱（adc1 通道，符合事件）', fontsize=16)

# 标注估计的 MIP 峰位（根据数据分布手动估计）
mip_est = coinc['adc1'].median()
ax.axvline(x=mip_est, color='red', linestyle='--', linewidth=2, label=f'中位数 ≈ {mip_est:.0f}')
ax.legend(fontsize=12)
plt.tight_layout()
plt.savefig('fig_能谱_0141.png', dpi=150)
plt.show()
print("已保存 fig_能谱_0141.png")

4.3 同时绘制 adc1 和 adc2 能谱

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].hist(coinc['adc1'], bins=80, alpha=0.8, color='steelblue', edgecolor='black')
axes[0].set_title('adc1 能谱（上层）')
axes[0].set_xlabel('adc1')
axes[0].set_ylabel('事件数')

axes[1].hist(coinc['adc2'], bins=80, alpha=0.8, color='orange', edgecolor='black')
axes[1].set_title('adc2 能谱（下层）')
axes[1].set_xlabel('adc2')

plt.suptitle('低楼层数据0141 — 双层能谱对比', fontsize=15, y=1.02)
plt.tight_layout()
plt.savefig('fig_双层能谱_0141.png', dpi=150)
plt.show()
print("已保存 fig_双层能谱_0141.png")

五、能谱的物理解读（约 15 分钟）

5.1 MIP 峰位的意义
- 峰位对应的 adc 值正比于缪子在闪烁体中沉积的平均能量。
- 不同阈值设置的探测器，峰位会不同（0141 约在 350-450 之间，SD 约在 530-580 之间）。

5.2 能量分辨率
- 能谱峰的宽度（半高全宽 FWHM）反映了探测器的能量分辨率。
- FWHM 越小，分辨率越好。

5.3 动手：对比两个数据集的能谱
- 将 DATA_FILE 改为 '低楼层数据SD.TXT'，重新运行。
- 观察：SD 的 MIP 峰位在哪里？与 0141 有什么不同？为什么？

六、课堂练习

练习 1：分别绘制 0141 和 SD 的 adc1 能谱，对比峰位和形状。
练习 2：尝试调整 bins 参数（如 50、80、150），观察直方图细节的变化。
练习 3：在能谱图上用 ax.axvline 标注你估计的 MIP 峰位。

七、常见问题与排错

| 问题 | 原因 | 解决方法 |
|------|------|----------|
| 能谱没有明显峰 | 数据量不够或阈值不对 | 增加采集时间，检查阈值设置 |
| 峰位偏移 | 探测器增益变化 | 检查探测器工作电压是否稳定 |
| 直方图全是噪声 | 未做符合筛选 | 确保使用 filter_coincidence 筛选后的数据 |

八、课后作业
1. 绘制 0141 符合事件的 adc1 和 adc2 能谱，标注估计的 MIP 峰位。
2. 思考：如果要测量不同材料对缪子的吸收效果，实验方案应该怎么设计？
