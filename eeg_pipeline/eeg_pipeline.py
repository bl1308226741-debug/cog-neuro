import mne
import matplotlib.pyplot as plt
from mne.preprocessing import ICA
# 使用MNE自带示例数据（MNE sample dataset）演示完整EEG预处理流程
# 真实数据替换 sample_data_raw_file 路径即可

# 读取数据
sample_data_folder = mne.datasets.sample.data_path()
sample_data_raw_file = sample_data_folder / 'MEG' / 'sample' / 'sample_audvis_raw.fif'
raw = mne.io.read_raw_fif(sample_data_raw_file, preload=True, verbose=False)

# 预处理
raw_eeg = raw.pick_types(eeg=True, meg=False)
raw_eeg.filter(l_freq=0.1, h_freq=40, verbose=False)
raw_eeg.set_eeg_reference('average', verbose=False)

# ICA
ica = ICA(n_components=20, random_state=42, method='infomax')
ica.fit(raw_eeg)
#ica.plot_components()
#ica.plot_sources(raw_eeg)
ica.exclude = [0, 5, 7, 10, 11, 19]
raw_clean = ica.apply(raw_eeg.copy())
print('去除完成，剩余通道：', len(raw_clean.ch_names))

raw_orig = mne.io.read_raw_fif(sample_data_raw_file, preload=True, verbose=False)
events = mne.find_events(raw_orig)
print(events[:5])
print(set(events[:, 2]))

event_id = {'left': 1, 'right': 2}
epochs = mne.Epochs(
    raw_clean, events, event_id,
    tmin=-0.2, tmax=0.5,
    baseline=(-0.2, 0),
    preload=True
)
print(epochs)
evoked_left  = epochs['left'].average()
evoked_right = epochs['right'].average()

print(evoked_left)
evoked_left.plot(picks=['EEG 058'])
plt.show()
evoked_left.plot_topomap(times=[0.1, 0.2, 0.3])
plt.show()