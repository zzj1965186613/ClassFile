#%%
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
plt.rcParams['font.sans-serif']=['SimHei']
plt.rcParams['axes.unicode_minus']=False
data=pd.read_excel("example_t.xlsx")
# data=pd.read_csv(r"D:\MDI jade\20230325--run1-1000du-La2CuO4.txt" , sep=" ")
data=data.dropna()
data
# %%
data["T/℃"] #按照列名读取整列数据，注意列名用单引号或双引号包含。
data.iloc[14] #根据行数读取数据
data.loc[0:10:2,"Ra/ohm":"Rd/ohm"] #按照标签读取其中的数据，其中列标签筛选数据
data[data["T/℃"]<50] #利用过滤读取温度列小于 50℃ 的数据结果，其中 data["T/℃"]<50是用于获得一个列表标记低于 50 的元素有哪些
data[data["Rd/ohm"].isna()] #列出 data 中 NaN 的项， pd.isna()判断数值是否为 NaN
# %%
data["T/℃"]
# %%
data.iloc[14]
# %%
data.loc[0:10:2,"Ra/ohm":"Rd/ohm"]
# %%
data[data["Rd/ohm"].isna()]
# %%
data.dropna(inplace=True) 
#dropna 用于删除 NaN 的数据， inplace 选型规定在源数据中进行删除操作而不是备份
#data=data.dropna() #与上面语句等效
data
# %%
data=pd.read_excel("example_t.xlsx")
data=data.dropna()
data
# %%
data.columns=["T","Ra","Rd"]
data
# %%
data["Rmean"]=1/2*(data["Rd"]+data["Ra"])
data
# %%
data["err"]=np.random.rand(len(data))*0.1*data["Ra"]
data
# %%
data.plot(x="T",y="Ra")
# data.plot(x="T",y=["Ra","Rd","Rmean","err"])
# %%
data[data["T"]%10==0].plot(kind="scatter",x="T",y="Rmean",yerr="err")
# %%
#正常显示中文和负号
plt.rcParams['font.sans-serif']=['SimHei']
plt.rcParams['axes.unicode_minus']=False
# %%
ax=data.plot(
x="T",y=["Ra","Rd","Rmean"], #plot 画线图
style=["*-","o-",">-"], #指定每条曲线的点和线的具体形状
label=["升温电阻","降温电阻","平均电阻"], #图例标签
title="升降温电阻曲线", #设置标题
xlim=[-10,150], #x 轴作图范围
ylim=[-10,1000] #y 轴作图范围
)
# %%
ax.set_xlabel("温度/℃")
ax.set_ylabel("电阻/ohm")
data.plot()

# %%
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
# %%
