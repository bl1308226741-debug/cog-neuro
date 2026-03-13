import random
import pandas as pd
from psychopy import visual, event, core
import matplotlib.pyplot as plt


LEFT = [-200,0]
RIGHT = [200,0]
trial = [
    {"word": "红", "color": "red", "cond": "congruent"},  # 字义=字色
    {"word": "红", "color": "green", "cond": "incongruent"} ,# 字义≠字色,
    {"word":"绿","color": "green", "cond": "congruent"},
    {"word": "绿", "color": "red", "cond": "incongruent"},
]
trial_list = trial * 2
random.shuffle(trial_list)

win = visual.Window(size=[800,600],color=[-1,-1,-1],units='pix')
rt_clock = core.Clock()

word = visual.TextStim(win, text="红", color="green")
feedback_text = visual.TextStim(win,text="",height=60)
results = {"color":[], "word":[], "cond":[],"rt":[],"acc":[]}
fixation = visual.TextStim(win, text='+', height=40)
idx = 0
total_trials = len(trial_list)

while idx < total_trials:

    fixation.draw()
    win.flip()
    core.wait(0.5)

    this_trial = trial_list[idx]
    word.color = this_trial["color"]

    word.draw()
    win.flip()
    rt_clock.reset()

    keys = event.waitKeys(keyList=["escape","j","f"],timeStamped=rt_clock)

    if keys:
        res_key, res_rt = keys[0]

        if res_key == "escape":
            break

        correct_key = 'f' if this_trial["color"] == "red" else "j"
        acc = 1 if res_key == correct_key else 0



        if acc == 1:
            feedback_text.text = "correct"
            feedback_text.color= "green"
        else:
            feedback_text.text= "wrong"
            feedback_text.color= "red"
        feedback_text.draw()
        win.flip()
        core.wait(0.5)

        results["color"].append(this_trial["color"])
        results["cond"].append(this_trial["cond"])
        results["rt"].append(res_rt)
        results["word"].append(this_trial["word"])
        results["acc"].append(acc)

        idx += 1
        win.flip()
        core.wait(1)

win.close()
df = pd.DataFrame(results)
ave= df[df["acc"]==1].groupby("cond")["rt"].mean()
print("\n--- 实验数据报告 ---")
print(df)
print(ave)
print("\n---")

ave = df.groupby("cond")["rt"].mean()
conditions = ['congruent', 'incongruent']
plt.bar(conditions, ave,color=['b','r'])
plt.ylabel('Mean RT (ms)')
plt.xlabel('Condition')
plt.title('Stroop Effect')
plt.show()