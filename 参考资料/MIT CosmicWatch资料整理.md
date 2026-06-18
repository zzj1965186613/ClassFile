# MIT CosmicWatch 资料整理

## 参考入口
- 项目首页: http://www.cosmicwatch.lns.mit.edu/
- Detector（核心教学页）: http://www.cosmicwatch.lns.mit.edu/detector
- Downloads（资源入口）: http://www.cosmicwatch.lns.mit.edu/downloads
- Start Measurement（在线测量入口）: http://www.cosmicwatch.lns.mit.edu/measure
- FAQ（常见问题/排错）: http://www.cosmicwatch.lns.mit.edu/faq
- News（教学动态/案例故事）: http://www.cosmicwatch.lns.mit.edu/news
- About（项目背景与人员）: http://www.cosmicwatch.lns.mit.edu/about
- GitHub（v2）: https://github.com/spenceraxani/CosmicWatch-Desktop-Muon-Detector-v2
- GitHub（v3X，当前主版本）: https://github.com/spenceraxani/CosmicWatch-Desktop-Muon-Detector-v3X
- 论文（v2）: https://arxiv.org/abs/1801.03029
- 论文（早期）: https://arxiv.org/abs/1606.01196

## 讲义设计模式（可直接借鉴）
- 动手导向的课程结构：Detector 页面采用“组件→原理→如何搭建→测量范例”的链路，天然适合课程章节化。
- 低成本、可复制的实验设计：强调自包含、USB供电、低功耗、可扩展（Arduino生态），便于大规模教学落地。
- 数据闭环清晰：提供 Start Measurement 入口，可接真实探测器或模拟数据；页面内置 Poisson 分布、时间间隔、幅度分布、平均值随时间变化等图表。
- 资源分发规范：明确指向 GitHub 仓库（含 Arduino 代码、Python 记录脚本），并给出系统适配提示（macOS 驱动、Linux 串口权限等）。
- 教学支撑完善：FAQ 覆盖计数率异常、OLED 显示、SiPM 参数、阈值设置等，可直接转化为“故障排查清单”。
- 叙事驱动：News 展示真实课堂/活动案例（如疫情期间为 MIT Junior Lab 配发探测器），提升课程说服力。

## 对你们课程的建议
- 讲义必须包含“环境准备/系统适配”章节（驱动、串口权限、软件安装）。
- 每个实验模块至少提供：采集参数设置→数据记录→可视化→统计分析→讨论。
- 增加“常见问题/排错清单”，覆盖连接、显示、计数率、阈值等高频问题。
- 提供“拓展阅读/论文入口”，方便高校课程提升理论深度。
