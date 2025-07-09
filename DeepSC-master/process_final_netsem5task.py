
# data = [
#         {
#             "Task_id": 0,
#             "Slice_id": 0,
#             "Similarity": 0.8797314146692785,
#             "Delay": 0.20828362392487126,
#             "S-SE": 0.08797314146692785
#         },
#         {
#             "Task_id": 1,
#             "Slice_id": 2,
#             "Similarity": 0.3473110025267463,
#             "Delay": 0.17080231863264062,
#             "S-SE": 0.03473110025267463
#         },
#         {
#             "Task_id": 2,
#             "Slice_id": 2,
#             "Similarity": 0.5260319637203694,
#             "Delay": 0.17080231863264062,
#             "S-SE": 0.05260319637203694
#         },
#         {
#             "Task_id": 3,
#             "Slice_id": 1,
#             "Similarity": 0.8337277348419677,
#             "Delay": 0.20113388534105953,
#             "S-SE": 0.08337277348419678
#         },
#         {
#             "Task_id": 4,
#             "Slice_id": 2,
#             "Similarity": 0.7946860642198462,
#             "Delay": 0.17080231863264062,
#             "S-SE": 0.07946860642198462
#         }
#     ]
data=[
        {
            "Task_id": 0,
            "Slice_id": 0,
            "Similarity": 0.8851310702367522,
            "Delay": 0.16296875860488844,
            "S-SE": 0.08851310702367522
        },
        {
            "Task_id": 1,
            "Slice_id": 2,
            "Similarity": 0.33594975644018615,
            "Delay": 0.12459984443925406,
            "S-SE": 0.033594975644018615
        },
        {
            "Task_id": 2,
            "Slice_id": 2,
            "Similarity": 0.5077265060920049,
            "Delay": 0.12459984443925406,
            "S-SE": 0.050772650609200484
        },
        {
            "Task_id": 3,
            "Slice_id": 1,
            "Similarity": 0.8418796009764936,
            "Delay": 0.11488375158484247,
            "S-SE": 0.08418796009764937
        },
        {
            "Task_id": 4,
            "Slice_id": 2,
            "Similarity": 0.7981231165598094,
            "Delay": 0.12459984443925406,
            "S-SE": 0.07981231165598093
        }
    ]



sum_task_0 = 0
sum_task_1 = 0
sum_task_2 = 0
sum_task_3 = 0
sum_task_4 = 0


for dict in data:
    task_id = dict["Task_id"]
    similarity = dict["Similarity"]
    delay = dict["Delay"]
 
    s_se = dict["S-SE"]

    if  task_id==0:
        if similarity>=0:
            sum_task_0 +=   delay
        else :
            sum_task_0 += 0
    elif task_id==1:
        if similarity>=0:
            sum_task_1 +=   delay
            sum_task_1 += 0
    elif task_id==2:
        if similarity>=0:
            sum_task_2 +=    delay
        else :
            sum_task_2 += 0
    elif task_id==3:
        if delay<=10000:
            sum_task_3 +=  delay
        else :
            sum_task_3 += 0
    elif task_id==4:
        if delay<=10000:
            sum_task_4 +=  delay
        else :
            sum_task_4 += 0
   









sum_0to6 = []
sum_7to9 = []
sum_0to6.append(sum_task_0)
sum_0to6.append(sum_task_1)
sum_0to6.append(sum_task_2)
sum_7to9.append(sum_task_3)
sum_7to9.append(sum_task_4)





print("前六个任务的值总的分别是",sum_0to6)
print("后三个任务的值总的分别是",sum_7to9)
print(len(sum_0to6))
print("前六个任务的值平均值是",sum(sum_0to6)/len(sum_0to6))
print("后三个任务的值总的分别是",sum(sum_7to9)/len(sum_7to9))
print("整体值为：", (sum(sum_0to6)+sum(sum_7to9))/(len(sum_0to6)+len(sum_7to9)))
                



    
# import json

# # 假设你的JSON文件名为data.json
# with open('./Records/netslice/SS/fitSNR/pso_netslice_random_SS_fitSNR_20250123_134350/pso_netslice_random_SS_fitSNR_20250123_134350.json', 'r') as file:
#     data = json.load(file)

# # 计算每个列表中similarity的总和
# sums = [sum(item['Similarity'] for item in sublist) for sublist in data]

# # 找到和最大的列表的位置
# max_index = sums.index(max(sums))

# print(f"和最大的列表的位置是: {max_index}")








# sem 5task

# [
#         {
#             "Task_id": 0,
#             "Slice_id": 0,
#             "Similarity": 0.8835144482021909,
#             "Delay": 0.10916585842502156,
#             "S-SE": 0.08835144482021909
#         },
#         {
#             "Task_id": 1,
#             "Slice_id": 0,
#             "Similarity": 0.8845303488050671,
#             "Delay": 0.10916585842502156,
#             "S-SE": 0.08845303488050671
#         },
#         {
#             "Task_id": 2,
#             "Slice_id": 1,
#             "Similarity": 0.8419633724732868,
#             "Delay": 0.49308577126462266,
#             "S-SE": 0.08419633724732868
#         },
#         {
#             "Task_id": 3,
#             "Slice_id": 1,
#             "Similarity": 0.8407207088083051,
#             "Delay": 0.49308577126462266,
#             "S-SE": 0.0840720708808305
#         },
#         {
#             "Task_id": 4,
#             "Slice_id": 2,
#             "Similarity": 0.7970474360206037,
#             "Delay": 0.11093039013296295,
#             "S-SE": 0.07970474360206037
#         }
#     ]



# net slice 5task
# [
#         {
#             "Task_id": 0,
#             "Slice_id": 0,
#             "Similarity": 0.8851310702367522,
#             "Delay": 0.16296875860488844,
#             "S-SE": 0.08851310702367522
#         },
#         {
#             "Task_id": 1,
#             "Slice_id": 2,
#             "Similarity": 0.33594975644018615,
#             "Delay": 0.12459984443925406,
#             "S-SE": 0.033594975644018615
#         },
#         {
#             "Task_id": 2,
#             "Slice_id": 2,
#             "Similarity": 0.5077265060920049,
#             "Delay": 0.12459984443925406,
#             "S-SE": 0.050772650609200484
#         },
#         {
#             "Task_id": 3,
#             "Slice_id": 1,
#             "Similarity": 0.8418796009764936,
#             "Delay": 0.11488375158484247,
#             "S-SE": 0.08418796009764937
#         },
#         {
#             "Task_id": 4,
#             "Slice_id": 2,
#             "Similarity": 0.7981231165598094,
#             "Delay": 0.12459984443925406,
#             "S-SE": 0.07981231165598093
#         }
#     ]
