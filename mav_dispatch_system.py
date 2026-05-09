import operator
import logging
from typing import Annotated, List, TypedDict

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("MAV_Agent")

# --- 1. 定义系统状态 ---
class SystemState(TypedDict):
    env_temp: float
    passenger_load: float
    risk_level: str
    decision_strategy: str
    reasoning_chain: Annotated[List[str], operator.add]

# --- 2. 模拟外部数据 API ---
def fetch_v2x_sensor_data():
    # 模拟从“土拨鼠”传感器获取数据
    return {"temp": 42.5, "humidity": 65.0}

# --- 3. 定义智能体逻辑 ---

def perception_agent(state: SystemState):
    """感知智能体：采集环境与路侧数据"""
    data = fetch_v2x_sensor_data()
    logger.info("Perception Agent: 数据采集完成 - 温度: %s", data['temp'])
    return {
        "env_temp": data['temp'],
        "reasoning_chain": [f"Step 1: 实时监测到路面高温 {data['temp']}°C"]
    }

def risk_analysis_agent(state: SystemState):
    """分析智能体：评估换乘支配度与客流风险"""
    temp = state["env_temp"]
    # 核心推理逻辑：高温导致乘客换乘忍耐度下降
    risk = "HIGH" if temp > 38 else "LOW"
    analysis_msg = f"Step 2: 基于热浪评估模型，换乘支配度下降风险为 {risk}"
    logger.info("Analysis Agent: %s", analysis_msg)
    return {
        "risk_level": risk,
        "reasoning_chain": [analysis_msg]
    }

def dispatch_decision_agent(state: SystemState):
    """决策智能体：生成 MAV 编组方案"""
    risk = state["risk_level"]
    
    if risk == "HIGH":
        # 针对高风险，拆分模块以提高发车频率
        strategy = "MAV 解编组策略：将 3-模块车辆拆分为独立单元，发车间隔缩短至 3 分钟，减少乘客站台暴露时间。"
    else:
        strategy = "标准编组策略：维持 3-模块串联，优化能源消耗效率。"
        
    logger.info("Decision Agent: 最终策略 - %s", strategy)
    return {
        "decision_strategy": strategy,
        "reasoning_chain": [f"Step 3: 执行决策 -> {strategy}"]
    }

# --- 4. 构建 LangGraph 工作流 ---
from langgraph.graph import StateGraph, END

def build_workflow():
    workflow = StateGraph(SystemState)
    
    workflow.add_node("perception", perception_agent)
    workflow.add_node("analysis", risk_analysis_agent)
    workflow.add_node("decision", dispatch_decision_agent)
    
    workflow.set_entry_point("perception")
    workflow.add_edge("perception", "analysis")
    workflow.add_edge("analysis", "decision")
    workflow.add_edge("decision", END)
    
    return workflow.compile()

if __name__ == "__main__":
    print("--- 启动 MAV 气候韧性调度 Agent 系统 ---")
    app = build_workflow()
    initial_state = {"reasoning_chain": []}
    
    for output in app.stream(initial_state):
        for node_name, result in output.items():
            if "reasoning_chain" in result:
                print(f"[{node_name}] Log: {result['reasoning_chain'][-1]}")

    print("\n--- 系统任务执行完毕 ---")