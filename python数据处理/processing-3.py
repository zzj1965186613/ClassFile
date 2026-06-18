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

fig=plt.figure()
ax1=plt.subplot(1,2,1)
ax2=plt.subplot(1,2,2)
ax1.plot(data["T"],data["Ra"])
ax1.set_xlabel("温度/℃",fontsize=12)
ax1.set_ylabel("升温电阻/ohm",fontsize=12)
ax1.set_title("多坐标轴结果显示")
ax2.plot(data["T"],data["Ra"],"b")
ax2.yaxis.label.set_color("b")
ax2.tick_params(axis="both",colors="b")

plt.show()