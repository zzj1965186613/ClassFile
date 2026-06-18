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


fig=plt.figure(figsize=(10,5))
ax1=plt.subplot(2,2,1)
ax1.plot(data["T"],data["Ra"],"b")
ax1.set_xlabel("温度/℃",fontsize=12)
ax1.set_ylabel("升温电阻/ohm",fontsize=12)
ax1.set_title("多坐标轴结果显示")
ax1.tick_params(axis="y",color="b")

ax2=plt.subplot(2,2,2)
ax2.plot(data["T"],data["err"],"r")
ax2.set_xlabel("温度误差值/ohm",color="y")
ax2.yaxis.label.set_color("r") #将坐标字体转设为相应的颜色
ax2.tick_params(axis="y",colors="r") #将刻度转为相应的颜色

ax3=plt.subplot(2,2,(3,4))
# ax3=ax1.twinx() # ax3 采用与 ax1 相同的 x 坐标作图
ax3.plot(data["T"],np.sin(data["Ra"]),"g*--")
# ax3.spines["right"].set_position(("axes",1.2)) #将在右侧的第三轴偏移，避免与第二轴重合。
ax3.set_ylabel(r"$sin(R_a)$")
ax3.yaxis.label.set_color("g") #将坐标字体转设为相应的颜色
ax3.tick_params(axis="y",colors="g") #将刻度转为相应的颜色
#Note:需要调节图片显示，ax3的y刻度线可能会看不到

plt.show()