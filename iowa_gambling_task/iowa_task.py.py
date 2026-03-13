import random
import pandas as pd
from psychopy import visual, core, event
import seaborn as sns
import matplotlib.pyplot as plt

def run_analysis_report(df):
    plt.figure(figsize=(8, 6))
    sns.barplot(x="signal", y="rt", data=df,palette="coolwarm")
    plt.title("Reaction Time by Signal Type")
    plt.tight_layout()
    plt.show()
    plt.figure(figsize=(10, 4))
    sns.lineplot(x="trial", y="balance", marker="o", data=df,color="green")
    plt.title("Total Balance Trend over 15 Trials")
    plt.grid(True)  # 加上网格线，看起来像交易软件
    plt.show()

def evaluate_outcome(choice, signal_type):
    if signal_type == "green" and choice == "j":
        return 200 if random.random() < 0.7 else -500
    elif signal_type == "red" and choice == "f":
        return 0
    else:
        return -300

total_balance = 2000
win = visual.Window(size=(800, 600), color=[-1,-1,-1],units='pix')
msg_text = visual.TextStim(win,text="",height=30)
signal_box = visual.Rect(win,size=[100,100],height=30,color="",units="pix")
feedback_text = visual.TextStim(win,text="",height=30)
results = {"trial": [], "signal": [], "choice": [], "rt": [], "profit": [], "balance": []}
rt_clock = core.Clock()

idx = 0
max_trial = 15

while idx < max_trial:
    if total_balance <= 0:
        msg_text.text = "余额不足！！"
        msg_text.draw()
        win.flip()
        core.wait(1)
        break

    msg_text.text = "+"
    msg_text.draw()
    win.flip()
    core.wait(0.5)

    this_signal = random.choice(["green", "red"])
    signal_box.fillColor = this_signal
    signal_box.draw()
    win.flip()
    rt_clock.reset()

    keys = event.waitKeys(keyList=["j", "f", "escape"],timeStamped=rt_clock,maxWait=2.0)

    if keys:
        res_key,res_rt = keys[0]
        if res_key == "escape":break
    else:
        res_key = 'None'
        res_rt = 2.0

    profit = evaluate_outcome(res_key, this_signal)
    total_balance += profit

    if profit > 0:
        feedback_text.text=f"Profit! +${profit}"
        feedback_text.color = "green"
    elif profit < 0:
        feedback_text.text = f"Loss! ${profit}"
        feedback_text.color = "red"
    else:
        feedback_text.text = "Safe (0)"
        feedback_text.color = "white"

    feedback_text.draw()
    win.flip()
    core.wait(1)

    results["trial"].append(idx+1)
    results["signal"].append(this_signal)
    results["choice"].append(res_key)
    results["rt"].append(res_rt)
    results["profit"].append(profit)
    results["balance"].append(total_balance)
    idx += 1

win.close()
df = pd.DataFrame(results)
df_clean = df[df["rt"]<1.5].copy()
print("\n" + "★"*40)
print("   EXPERIMENTAL SUMMARY REPORT   ")
print("★"*40)
print(df_clean)
if not df_clean.empty:
    df_clean["is_profit"] = df_clean["profit"]>0
    print("\n分析] 盈利与亏损状态下的反应时间对比：")
    print(df_clean.groupby("is_profit")["rt"].mean())

print(f"\n最终资产总额: ${total_balance:.2f}")
print("★"*40)
run_analysis_report(df)
