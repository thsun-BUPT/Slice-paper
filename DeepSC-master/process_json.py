# import json

# def process_dict(d):
#     """
#     递归处理字典，将 "ssimilarity" 的值除以 10，赋值给 "s_se"。
#     """
#     if isinstance(d, dict):  # 如果是字典
#         if "Similarity" in d:  # 检查是否存在 "ssimilarity" 键
#             d["S-SE"] = d["Similarity"] / 10
#         for key, value in d.items():  # 递归处理字典的值
#             process_dict(value)
#     elif isinstance(d, list):  # 如果是列表
#         for item in d:  # 递归处理列表的每个元素
#             process_dict(item)

# def process_json_file(input_file, output_file):
#     """
#     处理 JSON 文件中的数据，递归处理嵌套结构。
#     """
#     # 读取 JSON 文件
#     with open(input_file, 'r', encoding='utf-8') as f:
#         data = json.load(f)  # 加载 JSON 数据

#     # 递归处理数据
#     process_dict(data)

#     # 将处理后的数据写入输出文件
#     with open(output_file, 'w', encoding='utf-8') as f:
#         json.dump(data, f, ensure_ascii=False, indent=4)  # 保存 JSON 数据，格式化输出

#     print(f"处理完成，结果已保存到 {output_file}")

# if __name__ == "__main__":
#     process_json_file("./Records/noslice/SS/fitSNR/no_slice_random_SS_20250120_012308/origin_no_slice_random_SS_20250120_012308.json", "./Records/noslice/SS/fitSNR/no_slice_random_SS_20250120_012308/no_slice_random_SS_20250120_012308.json")

# import re
# import json

# def extract_sim_score(log_file):
#     """
#     从 .log 文件中提取 sim_score is  [xxx] 的值。
    
#     :param log_file: .log 文件路径
#     :return: 提取的 sim_score 值列表
#     """
#     sim_scores = []
#     with open(log_file, 'r', encoding='utf-8') as f:
#         for line in f:
#             # 使用正则表达式匹配 "sim_score is  [xxx]" 格式
#             match = re.search(r'sim_score is  \[(\d+\.\d+)\]', line)
#             if match:
#                 sim_scores.append(float(match.group(1)))  # 提取 xxx 并转换为浮点数
#     return sim_scores

# def update_json_with_sim_score(json_file, sim_scores, output_file):
#     """
#     用 sim_score 更新 JSON 文件中的 Similarity 和 S-SE 字段。
    
#     :param json_file: JSON 文件路径
#     :param sim_scores: 提取的 sim_score 值列表
#     :param output_file: 输出 JSON 文件路径
#     """
#     with open(json_file, 'r', encoding='utf-8') as f:
#         data = json.load(f)  # 加载 JSON 数据

#     # 遍历 JSON 数据并更新 Similarity 和 S-SE 字段
#     score_index = 0  # 用于跟踪 sim_scores 的索引
#     for list_item in data:  # 遍历每个列表
#         for dict_item in list_item:  # 遍历列表中的每个字典
#             if score_index < len(sim_scores):  # 确保 sim_scores 有足够的值
#                 if "Similarity" in dict_item and "S-SE" in dict_item:  # 检查字段是否存在
#                     dict_item["Similarity"] = sim_scores[score_index]  # 替换 Similarity 字段
#                     dict_item["S-SE"] = sim_scores[score_index] / 10  # 替换 S-SE 字段
#                     score_index += 1  # 移动到下一个 sim_score

#     # 将更新后的数据写入输出文件
#     with open(output_file, 'w', encoding='utf-8') as f:
#         json.dump(data, f, ensure_ascii=False, indent=4)  # 保存 JSON 数据，格式化输出

#     print(f"更新完成，结果已保存到 {output_file}")

# def main(log_file, json_file, output_file):
#     """
#     主函数：提取 sim_score 并更新 JSON 文件。
    
#     :param log_file: .log 文件路径
#     :param json_file: JSON 文件路径
#     :param output_file: 输出 JSON 文件路径
#     """
#     # 提取 sim_score
#     sim_scores = extract_sim_score(log_file)
#     if not sim_scores:
#         print("未找到 sim_score 数据！")
#         return

#     # 更新 JSON 文件
#     update_json_with_sim_score(json_file, sim_scores, output_file)


# # 示例调用
# if __name__ == "__main__":
#     log_file = "./Records/noslice/SS/fitSNR/no_slice_random_SS_20250120_012117/no_slice_random_SS_20250120_012117.log"  # 日志文件路径
#     json_file = "./Records/noslice/SS/fitSNR/no_slice_random_SS_20250120_012117/no_slice_random_SS_20250120_012117.json"  # JSON 文件路径
#     output_file = "./Records/noslice/SS/fitSNR/no_slice_random_SS_20250120_012117/processed_no_slice_random_SS_20250120_012117.json"  # 输出 JSON 文件路径
#     main(log_file, json_file, output_file)




import re
import json
# 日志内容
with open("/mnt/nfs/thsun/PytorchCodes/DeepSC_Code_copy/DeepSC-master/Records/netslice/SR/fitSNR/pso_netslice_random_SR_fitSNR_20250113_163709/pso_netslice_random_SR_fitSNR_20250113_163709.log", "r", encoding="utf-8") as file:
    log_content = file.read()

# 正则表达式
# pattern = r"切片号：(\d+).*?任务号：(\d+).*?sim_score:([\d.]+).*?delay_transmit is ([\d.]+)ms" %处理12dbSS
pattern = r"切片号：(\d+).*?任务号：(\d+).*?bleu_score: ([\d.]+).*?delay_transmit is  ([\d.]+)ms" 
#处理0dbSR

# 提取数据
matches = re.findall(pattern, log_content, re.DOTALL)

# 将提取的数据转换为字典列表
data = []
for match in matches:
    slice_id, task_id, sim_score, delay_transmit = match
    data.append({
        "Task_id": int(task_id)-1,
        "Slice_id": int(slice_id),
        "Similarity": float(sim_score)/10,
        "Delay": float(delay_transmit)
    })

with open("output1123.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

# import json

# # 示例 JSON 数据


# with open("output1123.json", "r", encoding="utf-8") as file:
#      json_data = file.read()
# # 加载 JSON 数据
# data = json.loads(json_data)

# # 遍历每个字典，处理 Similarity 并添加 S-SE
# for item in data:
#     if "Similarity" in item:
#         item["S-SE"] = item["Similarity"] / 10

# # 输出修改后的 JSON 数据
# print(json.dumps(data, indent=4))

# # 保存到文件（可选）
# with open("output11234.json", "w", encoding="utf-8") as f:
#     json.dump(data, f, ensure_ascii=False, indent=4)

# print("数据已保存到 output.json 文件中")




# import json

# # 示例 JSON 数据

# with open("output11234.json", "r", encoding="utf-8") as file:
#      json_data = file.read()

# # 加载 JSON 数据
# data = json.loads(json_data)

# # 将数据分组，每组 10 个字典
# group_size = 10
# grouped_data = [data[i:i + group_size] for i in range(0, len(data), group_size)]

# # 输出分组后的 JSON 数据
# # print(json.dumps(grouped_data, indent=4))

# # 保存到文件（可选）
# with open("final.json", "w", encoding="utf-8") as f:
#     json.dump(grouped_data, f, ensure_ascii=False, indent=4)

# print("数据已保存到 grouped_output.json 文件中")




# import json

# # 示例 JSON 数据
# with open("final.json", "r", encoding="utf-8") as file:
#      json_data = file.read()


# # 加载 JSON 数据
# data = json.loads(json_data)

# # 对每个列表中的字典按照 "任务号" 排序
# for group in data:
#     group.sort(key=lambda x: x["Task_id"])

# # # 输出排序后的 JSON 数据
# # print(json.dumps(data, indent=4))

# # 保存到文件（可选）
# with open("final.json", "w", encoding="utf-8") as f:
#     json.dump(data, f, ensure_ascii=False, indent=4)

# print("数据已保存到 sorted_output.json 文件中")