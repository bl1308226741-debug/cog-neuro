import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import scipy.stats as stats
from scipy.stats import levene
from xarray.ufuncs import equal


df = pd.read_csv("data/Behavior_Rawdata.csv", encoding="utf-8-sig")


df_clean = df.dropna(subset=["RT", "ACC"])  # 删空值试次
df_clean = df_clean[df_clean["ACC"] != 3]   # 删ACC=3的无效试次
df_clean["RT"] = pd.to_numeric(df_clean["RT"], errors="coerce")  # RT转数值
df_clean = df_clean[(df_clean["RT"] >= 100) & (df_clean["RT"] <= 3000)]  # 过滤RT
# 在读数据后，给Condition列重命名（简化标签）
df_clean["Condition"] = df_clean["Condition"].replace({
    "CVN target-unrelated": "CVN-unrel",
    "CV target-CV prime": "CV-CV",
    "CVN target-CVN prime": "CVN-CVN",

})
# 保存清洗后的数据
df_clean.to_csv(
    "data/clean_data_final.csv",
    index=False,
    encoding="utf-8-sig"  # 保存也用这个编码
)


# 验证结果
print("数据读取+清洗完成！")
print(f"原始试次数：{len(df)}")
print(f"清洗后试次数：{len(df_clean)}")
print(f"平均反应时：{df_clean['RT'].mean():.2f}ms")
print(f"中文列示例（Picture_Name）：{df_clean['Picture_Name'].iloc[0]}")

plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
sns.set_style("whitegrid")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(28, 7))


sns.barplot(
    data=df_clean,
    x="Condition",
    y="RT",
    hue="Condition",
    errorbar="se",
    capsize=0.1,
    ax=ax1,
    legend=False
)
ax1.set_title('不同实验条件下的平均反应时', fontsize=16, fontweight='bold')
ax1.set_xlabel('实验条件', fontsize=14, fontweight='bold')
ax1.set_ylabel('平均反应时（RT, ms）', fontsize=14, fontweight='bold')
ax1.set_ylim(680, 820)
ax1.tick_params(axis='x', rotation=60, labelsize=10)  #


sns.violinplot(data=df_clean,
    x="Condition",
    y="RT",
    linewidth=1,
    ax=ax2,
    legend=False
)
ax2.set_title('不同启动刺激下的反应时分布', fontsize=16, fontweight='bold')
ax2.set_xlabel('启动刺激', fontsize=14, fontweight='bold')
ax2.set_ylabel('反应时（RT, ms）', fontsize=14, fontweight='bold')
ax2.set_ylim(680, 820)
ax2.tick_params(axis='x', rotation=60, labelsize=10)

plt.tight_layout(pad=2)

plt.tight_layout()
plt.savefig("RT_two_plots.png", dpi=300, bbox_inches='tight')
plt.show()

cond1 = "CV target-CVN prime"
cond2 = "CVN target-unrelated prime"

g1 = df_clean[df_clean["Condition"] == cond1]["RT"]
g2 = df_clean[df_clean["Condition"] == cond2]["RT"]

print("=== 两组基本信息 ===")
print(f"{cond1}: n={len(g1)}, M={g1.mean():.2f}, SD={g1.std():.2f}")
print(f"{cond2}: n={len(g2)}, M={g2.mean():.2f}, SD={g2.std():.2f}")

# 方差 + t检验
levene_p = stats.levene(g1, g2)[1]
equal_var = levene_p > 0.05
t, p = stats.ttest_ind(g1, g2, equal_var=equal_var)

print("\n=== 独立样本t检验 ===")
print(f"t={t:.4f}, p={p:.4f}")
print("差异显著" if p < 0.05 else "差异不显著")

plot_df = pd.DataFrame({
    "RT": pd.concat([g1, g2]),
    "Condition": ["相关"]*len(g1) + ["无关"]*len(g2)
})
plt.figure(figsize=(10, 6))
sns.barplot(x="Condition", y="RT", data=plot_df)
plt.title(f"t={t:.2f}, p={p:.4f}")
plt.tight_layout()
plt.show()
