import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
data=pd.read_excel("example_t.xlsx")
data=data.dropna()
data.columns=["T","Ra","Rd"]
data["Rmean"]=1/2*(data["Rd"]+data["Ra"])
data["err"]=np.random.rand(len(data))*0.1*data["Ra"]
plt.rcParams['font.sans-serif']=['SimHei']
plt.rcParams['axes.unicode_minus']=False
ax=data.plot(
x="T",y=["Ra","Rd","Rmean"], #plot 画线图
style=["*-","o-",">-"], #指定每条曲线的点和线的具体形状
label=["升温电阻","降温电阻","平均电阻"], #图例标签
title="升降温电阻曲线", #设置标题
xlim=[-10,150], #x 轴作图范围
ylim=[-10,1000] #y 轴作图范围
)
ax.set_xlabel("温度/℃")
ax.set_ylabel("电阻/ohm")
ax.annotate(
r"$R_{mean}=\frac{R_a+R_d}{2}$",#开头的 r 是必须的，否则不能输入Latex 语言标记的文字内容
xy=tuple(data.loc[5,["T","Rmean"]]),# 箭头所在位置
# xycoords='data', #默认值， xy 坐标是数据的坐标，也可以指定图像位置
textcoords='offset points',#指定文字位置的参考形式，确定 xytest 的坐标是相对坐标
xytext=(+30,-40),#文字框左下角的坐标，此处+， -代表在箭头基础上的偏移
fontsize=16, #字体大小
#arrowprops=dict(arrowstyle="->",connectionstyle="arc3,rad=-.5")
#箭头特性，弯箭头
arrowprops=dict(facecolor='black', shrink=0.05),#箭头特性，
)
plt.show()
