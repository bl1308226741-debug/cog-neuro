# cog-neuro
认知神经科学 Python学习记录
# 认知神经科学 RA Python 学习记录

认知神经科学方向RA的Python学习记录，包含实验范式、EEG数据处理、行为数据分析和计算建模。

## 项目内容

### 1. Stroop任务 (`stroop/`)
使用PsychoPy实现经典Stroop色词干扰实验，记录反应时和正确率。

### 2. EEG预处理流程 (`eeg_pipeline/`)
使用MNE-Python实现完整EEG预处理：滤波、平均参考、ICA去伪迹、分段、叠加平均。

### 3. 计算建模 (`computational_modeling/`)
基于强化学习RPE模型，模拟快慢学习者在奖励消失前后的期望值变化。

### 4. Iowa赌博任务 (`iowa_gambling_task/`)
使用PsychoPy实现Iowa赌博任务，模拟风险决策实验范式。

### 5. 行为数据分析 (`behavioral_analysis/`)
真实实验数据的清洗、可视化和统计分析（独立样本t检验）。

## 环境依赖
- Python 3.10
- PsychoPy
- MNE-Python
- NumPy, Pandas, SciPy, Matplotlib, Seaborn