import matplotlib.pyplot as plt

v_expected_a = 0
v_expected_b = 0
alpha_a= 0.6
alpha_b= 0.1
history_a = []
history_b = []

idx = 0
max_trial =30
while idx < max_trial:
    if idx <= 15:
        reward = 100
    else: reward = 0
    idx += 1

    rpe_a = reward - v_expected_a
    v_expected_a += alpha_a * rpe_a
    rpe_b = reward - v_expected_b
    v_expected_b += alpha_b * rpe_b
    history_a.append(v_expected_a)
    history_b.append(v_expected_b)


plt.figure(figsize=(10, 6))
plt.plot(history_a, marker='o', color='b', label='Fast Learner (alpha=0.6)')
plt.plot(history_b, marker='o', color='g', label='Slow Learner (alpha=0.1)')
plt.axvline(x=14.5, color='r', linestyle='--', label='Reward Stops')
plt.title("RPE Model: Fast vs Slow Learners", fontsize=14)
plt.xlabel("Trial Number", fontsize=12)
plt.ylabel("Expected Value (V)", fontsize=12)
plt.legend()
plt.grid(alpha=0.3)
plt.show()

