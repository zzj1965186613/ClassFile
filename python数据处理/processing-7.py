#%%
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
# data=pd.read_excel("example_t.xlsx")
data=pd.read_csv(r"D:\MDI jade\20230325--run1-1000du-La2CuO4.txt" , sep="   ")
# data=data.dropna()
data
# %%
data.columns=["rad","Y"]
data=data[data["rad"]>10]
data=data[data["rad"]<90.1]
data
# %%
plt.rcParams['font.sans-serif']=['SimHei']
plt.rcParams['axes.unicode_minus']=False
data.plot(x="rad",y="Y",
          title="特征峰曲线图",
        #   kind="scatter"
          )
# %%
