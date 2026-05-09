# MAV-Climate-Resilient-Agent

## 项目背景
本项目是一个基于大语言模型（LLM）驱动的多 Agent 协同系统，专门用于**城市模块化自动驾驶公交（MAV）**在极端气候（如热浪、暴雨）背景下的动态调度优化。

### 核心痛点
1. **换乘行为预测难**：极端高温下乘客的换乘意愿（支配度）会发生非线性改变。
2. **调度灵活性不足**：传统公交无法根据实时环境反馈快速调整车辆运力结构。

### 技术架构：多 Agent 长链推理
系统由三个核心智能体协作完成决策闭环：
- **Perception Agent (感知层)**：通过 API 接入气象站与 V2X 路侧传感器数据。
- **Analysis Agent (风险评估层)**：利用长链推理模型评估极端环境对客流流失的影响。
- **Decision Agent (调度决策层)**：生成 MAV 的模块化编组方案（Coupling/Decoupling）。

## 安装指南
```bash
git clone [https://github.com/your-username/MAV-Climate-Resilient-Agent.git](https://github.com/your-username/MAV-Climate-Resilient-Agent.git)
cd MAV-Climate-Resilient-Agent
pip install -r requirements.txt