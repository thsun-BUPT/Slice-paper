# import json

# def process_semcom_data(file_path):
#     # 读取JSON文件
#     with open("./Records/netslice/SS/fitTASK/pso_netslice_random_SS_fit5TASK_20250122_002553/pso_netslice_random_SS_fit5TASK_20250122_002553.json", 'r') as f:
#         data = json.load(f)
    
#     results = []
    
#     # 遍历每个迭代
#     for iteration_idx, iteration in enumerate(data):
#         iteration_results = {
#             "iteration": iteration_idx + 1,
#             "high_fidelity": [],
#             "real_time": []
#         }
        
#         # 处理每个任务
#         for task in iteration:
#             task_id = task["Task_id"]
#             similarity = task["Similarity"]
#             delay = task["Delay"]
#             s_se = task["S-SE"]
            
#             # 确定任务类型并计算KPI
#             if task_id in [0, 1, 2]:  # 高保真任务
#                 kpi = s_se + 1.2 * similarity - 0.8 * delay
#                 task_type = "High-Fidelity"
#                 target_list = iteration_results["high_fidelity"]
#             elif task_id in [3, 4]:  # 实时任务
#                 kpi = s_se + 0.8 * similarity - 1.2 * delay
#                 task_type = "Real-Time"
#                 target_list = iteration_results["real_time"]
#             else:
#                 raise ValueError(f"Invalid Task_id: {task_id}")

#             # 存储结果
#             task_result = {
#                 "task_id": task_id,
#                 "task_type": task_type,
#                 "S-SE": round(s_se, 4),
#                 "SS": round(similarity, 4),
#                 "Delay": round(delay, 4),
#                 "KPI": round(kpi, 4)
#             }
#             target_list.append(task_result)
        
#         results.append(iteration_results)
    
#     return results

# def print_results(results):
#     """格式化打印结果"""
#     for iteration in results:
#         print(f"\n=== Iteration {iteration['iteration']} ===")
        
#         print("\nHigh-Fidelity Tasks:")
#         for task in iteration["high_fidelity"]:
#             print(f"Task {task['task_id']}: "
#                   f"S-SE={task['S-SE']}, SS={task['SS']}, "
#                   f"Delay={task['Delay']}, KPI={task['KPI']}")
            
#         print("\nReal-Time Tasks:")
#         for task in iteration["real_time"]:
#             print(f"Task {task['task_id']}: "
#                   f"S-SE={task['S-SE']}, SS={task['SS']}, "
#                   f"Delay={task['Delay']}, KPI={task['KPI']}")

# # 使用示例
# if __name__ == "__main__":
#     # 假设文件保存为 pso_netslice_random_SS_fit5TASK_20250122_002553.json
#     processed_data = process_semcom_data("pso_netslice_random_SS_fit5TASK_20250122_002553.json")
#     print_results(processed_data)

#     # 获取第一个迭代的第一个任务详细数据示例
#     example_task = processed_data[0]["high_fidelity"][0]
#     print("\n示例输出格式：")
#     print(f"Task {example_task['task_id']} ({example_task['task_type']})")
#     print(f"S-SE: {example_task['S-SE']}, SS: {example_task['SS']}")
#     print(f"Delay: {example_task['Delay']}, KPI: {example_task['KPI']}")

import json
from collections import defaultdict

def process_semcom_data(file_path):
    with open("./Records/netslice/SS/fitTASK/pso_netslice_random_SS_fit5TASK_20250122_002553/pso_netslice_random_SS_fit5TASK_20250122_002553.json", 'r') as f:
        data = json.load(f)
    
    
    # ========== 新增：全局指标范围统计 ==========
    all_s_se, all_ss, all_delay = [], [], []
    for iteration in data:
        for task in iteration:
            all_s_se.append(task["S-SE"])
            all_ss.append(task["Similarity"])
            all_delay.append(task["Delay"])
    
    # 计算全局归一化参数
    global_stats = {
        "s_se": {"min": min(all_s_se), "max": max(all_s_se)},
        "ss": {"min": min(all_ss), "max": max(all_ss)},
        "delay": {"min": min(all_delay), "max": max(all_delay)}
    }
    
    # ========== 归一化函数 ==========
    def normalize(val, metric):
        return (val - global_stats[metric]["min"]) / (
            global_stats[metric]["max"] - global_stats[metric]["min"] + 1e-9)
    
    # ========== 数据处理主逻辑 ==========
    all_iterations = []
    global_hf_stats = defaultdict(list)
    global_rt_stats = defaultdict(list)
    
    for iter_idx, iteration in enumerate(data):
        iter_stats = {
            "iteration": iter_idx + 1,
            "total": {"s_se": 0, "ss": 0, "delay": 0, "kpi": 0, "count": 0},
            "hf": {"s_se": 0, "ss": 0, "delay": 0, "kpi": 0, "count": 0},
            "rt": {"s_se": 0, "ss": 0, "delay": 0, "kpi": 0, "count": 0}
        }
        
        for task in iteration:
            # 原始指标
            s_se = task["S-SE"]
            ss = task["Similarity"]
            delay = task["Delay"]
            
            # 归一化指标（用于KPI计算）
            norm_s_se = normalize(s_se, "s_se")
            norm_ss = normalize(ss, "ss")
            norm_delay = normalize(delay, "delay")
            
            # 计算KPI
            if task["Task_id"] in [0, 1, 2]:
                kpi = norm_s_se + 1.2*norm_ss - 0.8*norm_delay
                target = "hf"
            else:
                kpi = norm_s_se + 0.8*norm_ss - 1.2*norm_delay
                target = "rt"
            
            # ========== 更新迭代统计 ==========
            # 总统计（使用原始值）
            iter_stats["total"]["count"] += 1
            iter_stats["total"]["s_se"] += s_se
            iter_stats["total"]["ss"] += ss
            iter_stats["total"]["delay"] += delay
            iter_stats["total"]["kpi"] += kpi
            
            # 分类统计（使用原始值）
            iter_stats[target]["count"] += 1
            iter_stats[target]["s_se"] += s_se
            iter_stats[target]["ss"] += ss
            iter_stats[target]["delay"] += delay
            iter_stats[target]["kpi"] += kpi
            
            # 更新全局统计
            if target == "hf":
                global_hf_stats["s_se"].append(s_se)
                global_hf_stats["ss"].append(ss)
                global_hf_stats["delay"].append(delay)
                global_hf_stats["kpi"].append(kpi)
            else:
                global_rt_stats["s_se"].append(s_se)
                global_rt_stats["ss"].append(ss)
                global_rt_stats["delay"].append(delay)
                global_rt_stats["kpi"].append(kpi)
        
        # ========== 计算平均值 ==========
        for category in ["total", "hf", "rt"]:
            if iter_stats[category]["count"] > 0:
                iter_stats[category]["s_se"] /= iter_stats[category]["count"]
                iter_stats[category]["ss"] /= iter_stats[category]["count"]
                iter_stats[category]["delay"] /= iter_stats[category]["count"]
                iter_stats[category]["kpi"] /= iter_stats[category]["count"]
        
        all_iterations.append(iter_stats)
    
    # ========== 找到最佳迭代 ==========
    best_iter = max(all_iterations, key=lambda x: x["total"]["kpi"])
    
    # ========== 计算全局平均 ==========
    def calc_global_avg(stats):
        return {
            "s_se": round(sum(stats["s_se"])/len(stats["s_se"]), 4),
            "ss": round(sum(stats["ss"])/len(stats["ss"]), 4),
            "delay": round(sum(stats["delay"])/len(stats["delay"]), 4),
            "kpi": round(sum(stats["kpi"])/len(stats["kpi"]), 4)
        }
    
    return {
        "all_iterations": all_iterations,
        "best_iteration": best_iter,
        "global_hf": calc_global_avg(global_hf_stats),
        "global_rt": calc_global_avg(global_rt_stats),
        "global_norm_params": global_stats
    }

def print_results(results):
    # 打印全局统计
    print("=== Global Statistics ===")
    print("[High-Fidelity]")
    print(f"  S-SE: {results['global_hf']['s_se']} (原始值)")
    print(f"  SS: {results['global_hf']['ss']}")
    print(f"  Delay: {results['global_hf']['delay']}")
    print(f"  KPI: {results['global_hf']['kpi']} (归一化后计算)\n")
    
    print("[Real-Time]")
    print(f"  S-SE: {results['global_rt']['s_se']}")
    print(f"  SS: {results['global_rt']['ss']}")
    print(f"  Delay: {results['global_rt']['delay']}")
    print(f"  KPI: {results['global_rt']['kpi']}\n")
    
    # 打印最佳迭代
    best = results["best_iteration"]
    print(f"=== Best Iteration (#{best['iteration']}) ===")
    print("[Overall]")
    print(f"  Avg S-SE: {round(best['total']['s_se'], 4)}")
    print(f"  Avg SS: {round(best['total']['ss'], 4)}")
    print(f"  Avg Delay: {round(best['total']['delay'], 4)}")
    print(f"  Avg KPI: {round(best['total']['kpi'], 4)}\n")
    
    print("[High-Fidelity]")
    print(f"  Avg S-SE: {round(best['hf']['s_se'], 4)}")
    print(f"  Avg SS: {round(best['hf']['ss'], 4)}")
    print(f"  Avg Delay: {round(best['hf']['delay'], 4)}")
    print(f"  Avg KPI: {round(best['hf']['kpi'], 4)}\n")
    
    print("[Real-Time]")
    print(f"  Avg S-SE: {round(best['rt']['s_se'], 4)}")
    print(f"  Avg SS: {round(best['rt']['ss'], 4)}")
    print(f"  Avg Delay: {round(best['rt']['delay'], 4)}")
    print(f"  Avg KPI: {round(best['rt']['kpi'], 4)}")

# 使用示例
if __name__ == "__main__":
    results = process_semcom_data("pso_netslice_random_SS_fit5TASK_20250122_002553.json")
    print_results(results)
    print("\n归一化参数:", {k: {kk: round(vv,4) for kk,vv in v.items()} 
                          for k,v in results["global_norm_params"].items()})