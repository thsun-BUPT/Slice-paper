
# data=  [
#         {
#             "Task_id": 0,
#             "Slice_id": 1,
#             "Similarity": 0.3859631916753317,
#             "Delay": 0.7289814443584495,
#             "S-SE": 0.03859631916753317
#         },
#         {
#             "Task_id": 1,
#             "Slice_id": 0,
#             "Similarity": 0.8854431391668137,
#             "Delay": 0.41822022638747397,
#             "S-SE": 0.08854431391668137
#         },
#         {
#             "Task_id": 2,
#             "Slice_id": 0,
#             "Similarity": 0.8860068513844372,
#             "Delay": 0.41822022638747397,
#             "S-SE": 0.08860068513844373
#         },
#         {
#             "Task_id": 3,
#             "Slice_id": 2,
#             "Similarity": 0.3386755809405444,
#             "Delay": 0.06864096276803297,
#             "S-SE": 0.03386755809405444
#         },
#         {
#             "Task_id": 4,
#             "Slice_id": 1,
#             "Similarity": 0.8411634195944799,
#             "Delay": 0.7289814443584495,
#             "S-SE": 0.08411634195944799
#         },
#         {
#             "Task_id": 5,
#             "Slice_id": 1,
#             "Similarity": 0.8436384652472144,
#             "Delay": 0.7289814443584495,
#             "S-SE": 0.08436384652472144
#         },
#         {
#             "Task_id": 6,
#             "Slice_id": 1,
#             "Similarity": 0.8424076210399484,
#             "Delay": 0.7289814443584495,
#             "S-SE": 0.08424076210399484
#         },
#         {
#             "Task_id": 7,
#             "Slice_id": 1,
#             "Similarity": 0.596502929849259,
#             "Delay": 0.7289814443584495,
#             "S-SE": 0.0596502929849259
#         },
#         {
#             "Task_id": 8,
#             "Slice_id": 1,
#             "Similarity": 0.5949549584730269,
#             "Delay": 0.7289814443584495,
#             "S-SE": 0.059495495847302696
#         },
#         {
#             "Task_id": 9,
#             "Slice_id": 2,
#             "Similarity": 0.8008495062632055,
#             "Delay": 0.06864096276803297,
#             "S-SE": 0.08008495062632055
#         }
#     ]


# sum_task_0 = 0
# sum_task_1 = 0
# sum_task_2 = 0
# sum_task_3 = 0
# sum_task_4 = 0
# sum_task_5 = 0
# sum_task_6 = 0
# sum_task_7 = 0
# sum_task_8 = 0
# sum_task_9 = 0
# # sum_task_10 = 0
# # sum_task_11 = 0
# # sum_task_12 = 0
# # sum_task_13 = 0
# # sum_task_14 = 0

# for dict in data:
#     task_id = dict["Task_id"]
#     similarity = dict["Similarity"]
#     delay = dict["Delay"]
 
#     s_se = dict["S-SE"]

#     if  task_id==0:
#         # if similarity>=0:
#         #     sum_task_0 +=   similarity
#         # else :
#         #     sum_task_0 += 0
#         sum_task_0 +=   similarity
        

#     elif task_id==1:
#         # if similarity>=0:
#         #     sum_task_1 +=   similarity
#         # else :
#         #     sum_task_1 += 0
#         sum_task_1 +=   similarity
#     elif task_id==2:
#         # if similarity>=0:
#         #     sum_task_2 +=   similarity
#         # else :
#         #     sum_task_2 += 0
#         sum_task_2 +=   similarity
#     elif task_id==3:
#         # if similarity>=0:
#         #     sum_task_3 +=   similarity
#         # else :
#         #     sum_task_3 += 0
#         sum_task_3 +=   similarity
#     elif task_id==4:
#         # if similarity>=0:
#         #     sum_task_4 +=   similarity
#         # else :
#         #     sum_task_4 += 0
#         sum_task_4 +=   similarity
#     elif task_id==5:
#         # if similarity>=0:
#         #     sum_task_5 +=   similarity
#         # else :
#         #     sum_task_5 += 0
#         sum_task_5 +=   similarity
#     elif task_id==6:
#         # if similarity>=0:
#         #     sum_task_6 +=   similarity
#         # else :
#         #     sum_task_6 += 0
#         sum_task_6 +=   similarity
#     elif task_id==7:
#         # if similarity>=0:
#         #     sum_task_7 +=   similarity
#         # else :
#         #     sum_task_7 += 0
#         sum_task_7 +=   similarity
#     elif task_id==8:
#         # if similarity>=0:
#         #     sum_task_8 +=   similarity
#         # else :
#         #     sum_task_8 += 0
#         sum_task_8 +=   similarity
#     elif task_id==9:
#         # if similarity>=0:
#         #     sum_task_9 +=   similarity
#         # else :
#         #     sum_task_9 += 0
#         sum_task_9 +=   similarity












# sum_0to6 = []
# sum_7to9 = []
# sum_0to6.append(sum_task_0)
# sum_0to6.append(sum_task_1)
# sum_0to6.append(sum_task_2)
# sum_0to6.append(sum_task_3)
# sum_0to6.append(sum_task_4)
# sum_0to6.append(sum_task_5)
# sum_0to6.append(sum_task_6)
# sum_7to9.append(sum_task_7)
# sum_7to9.append(sum_task_8)


# sum_7to9.append(sum_task_9)
# # sum_7to9.append(sum_task_10)
# # sum_7to9.append(sum_task_11)
# # sum_7to9.append(sum_task_12)
# # sum_7to9.append(sum_task_13)
# # sum_7to9.append(sum_task_14)


# print("前六个任务的值总的分别是",sum_0to6)
# print("后三个任务的值总的分别是",sum_7to9)
# print(len(sum_0to6))
# print("前六个任务的值平均值是",sum(sum_0to6)/len(sum_0to6))
# print("后三个任务的值总的分别是",sum(sum_7to9)/len(sum_7to9))
# print("整体值为：", (sum(sum_0to6)+sum(sum_7to9))/(len(sum_0to6)+len(sum_7to9)))
                



    
# # import json

# # # 假设你的JSON文件名为data.json
# # with open('./Records/netslice/SS/fitSNR/pso_netslice_random_SS_fitSNR_20250127_211342/pso_netslice_random_SS_fitSNR_20250127_211342.json', 'r') as file:
# #     data = json.load(file)

# # # 计算每个列表中similarity的总和
# # sums = [sum(item['Similarity'] for item in sublist) for sublist in data]

# # # 找到和最大的列表的位置
# # max_index = sums.index(max(sums))

# # print(f"和最大的列表的位置是: {max_index}")








# # sem 5task

# # [
# #         {
# #             "Task_id": 0,
# #             "Slice_id": 0,
# #             "Similarity": 0.8835144482021909,
# #             "Delay": 0.10916585842502156,
# #             "S-SE": 0.08835144482021909
# #         },
# #         {
# #             "Task_id": 1,
# #             "Slice_id": 0,
# #             "Similarity": 0.8845303488050671,
# #             "Delay": 0.10916585842502156,
# #             "S-SE": 0.08845303488050671
# #         },
# #         {
# #             "Task_id": 2,
# #             "Slice_id": 1,
# #             "Similarity": 0.8419633724732868,
# #             "Delay": 0.49308577126462266,
# #             "S-SE": 0.08419633724732868
# #         },
# #         {
# #             "Task_id": 3,
# #             "Slice_id": 1,
# #             "Similarity": 0.8407207088083051,
# #             "Delay": 0.49308577126462266,
# #             "S-SE": 0.0840720708808305
# #         },
# #         {
# #             "Task_id": 4,
# #             "Slice_id": 2,
# #             "Similarity": 0.7970474360206037,
# #             "Delay": 0.11093039013296295,
# #             "S-SE": 0.07970474360206037
# #         }
# #     ]


# # sem 15task
# # [
# #         {
# #             "Task_id": 0,
# #             "Slice_id": 0,
# #             "Similarity": 0.8832977113122428,
# #             "Delay": 0.2582518387971972,
# #             "S-SE": 0.08832977113122428
# #         },
# #         {
# #             "Task_id": 1,
# #             "Slice_id": 0,
# #             "Similarity": 0.8832928818310739,
# #             "Delay": 0.2582518387971972,
# #             "S-SE": 0.0883292881831074
# #         },
# #         {
# #             "Task_id": 2,
# #             "Slice_id": 0,
# #             "Similarity": 0.8834943092676052,
# #             "Delay": 0.2582518387971972,
# #             "S-SE": 0.08834943092676052
# #         },
# #         {
# #             "Task_id": 3,
# #             "Slice_id": 0,
# #             "Similarity": 0.8827597611774552,
# #             "Delay": 0.2582518387971972,
# #             "S-SE": 0.08827597611774553
# #         },
# #         {
# #             "Task_id": 4,
# #             "Slice_id": 0,
# #             "Similarity": 0.8821770216331862,
# #             "Delay": 0.2582518387971972,
# #             "S-SE": 0.08821770216331862
# #         },
# #         {
# #             "Task_id": 5,
# #             "Slice_id": 0,
# #             "Similarity": 0.8834973399915665,
# #             "Delay": 0.2582518387971972,
# #             "S-SE": 0.08834973399915666
# #         },
# #         {
# #             "Task_id": 6,
# #             "Slice_id": 1,
# #             "Similarity": 0.8376945327795721,
# #             "Delay": 0.4091406295726467,
# #             "S-SE": 0.0837694532779572
# #         },
# #         {
# #             "Task_id": 7,
# #             "Slice_id": 1,
# #             "Similarity": 0.8400053153674295,
# #             "Delay": 0.4091406295726467,
# #             "S-SE": 0.08400053153674295
# #         },
# #         {
# #             "Task_id": 8,
# #             "Slice_id": 1,
# #             "Similarity": 0.838309803895854,
# #             "Delay": 0.4091406295726467,
# #             "S-SE": 0.08383098038958539
# #         },
# #         {
# #             "Task_id": 9,
# #             "Slice_id": 1,
# #             "Similarity": 0.8386451580862146,
# #             "Delay": 0.4091406295726467,
# #             "S-SE": 0.08386451580862146
# #         },
# #         {
# #             "Task_id": 10,
# #             "Slice_id": 1,
# #             "Similarity": 0.8387883554669894,
# #             "Delay": 0.4091406295726467,
# #             "S-SE": 0.08387883554669893
# #         },
# #         {
# #             "Task_id": 11,
# #             "Slice_id": 2,
# #             "Similarity": 0.7988664469380974,
# #             "Delay": 0.08435101698459681,
# #             "S-SE": 0.07988664469380974
# #         },
# #         {
# #             "Task_id": 12,
# #             "Slice_id": 2,
# #             "Similarity": 0.800430424419658,
# #             "Delay": 0.08435101698459681,
# #             "S-SE": 0.08004304244196579
# #         },
# #         {
# #             "Task_id": 13,
# #             "Slice_id": 2,
# #             "Similarity": 0.7979564673896096,
# #             "Delay": 0.08435101698459681,
# #             "S-SE": 0.07979564673896096
# #         },
# #         {
# #             "Task_id": 14,
# #             "Slice_id": 2,
# #             "Similarity": 0.7973127662413138,
# #             "Delay": 0.08435101698459681,
# #             "S-SE": 0.07973127662413138
# #         }
# #     ]


# # net slice 5task
# # [
# #         {
# #             "Task_id": 0,
# #             "Slice_id": 0,
# #             "Similarity": 0.8851310702367522,
# #             "Delay": 0.16296875860488844,
# #             "S-SE": 0.08851310702367522
# #         },
# #         {
# #             "Task_id": 1,
# #             "Slice_id": 2,
# #             "Similarity": 0.33594975644018615,
# #             "Delay": 0.12459984443925406,
# #             "S-SE": 0.033594975644018615
# #         },
# #         {
# #             "Task_id": 2,
# #             "Slice_id": 2,
# #             "Similarity": 0.5077265060920049,
# #             "Delay": 0.12459984443925406,
# #             "S-SE": 0.050772650609200484
# #         },
# #         {
# #             "Task_id": 3,
# #             "Slice_id": 1,
# #             "Similarity": 0.8418796009764936,
# #             "Delay": 0.11488375158484247,
# #             "S-SE": 0.08418796009764937
# #         },
# #         {
# #             "Task_id": 4,
# #             "Slice_id": 2,
# #             "Similarity": 0.7981231165598094,
# #             "Delay": 0.12459984443925406,
# #             "S-SE": 0.07981231165598093
# #         }
# #     ]

# # net slice 15task
# # [
# #         {
# #             "Task_id": 0,
# #             "Slice_id": 1,
# #             "Similarity": 0.3829520314259621,
# #             "Delay": 0.23721782919433831,
# #             "S-SE": 0.03829520314259621
# #         },
# #         {
# #             "Task_id": 1,
# #             "Slice_id": 0,
# #             "Similarity": 0.8829108430759384,
# #             "Delay": 0.14151457155662675,
# #             "S-SE": 0.08829108430759383
# #         },
# #         {
# #             "Task_id": 2,
# #             "Slice_id": 0,
# #             "Similarity": 0.8841695590144009,
# #             "Delay": 0.14151457155662675,
# #             "S-SE": 0.08841695590144008
# #         },
# #         {
# #             "Task_id": 3,
# #             "Slice_id": 1,
# #             "Similarity": 0.3878547277901191,
# #             "Delay": 0.23721782919433831,
# #             "S-SE": 0.03878547277901191
# #         },
# #         {
# #             "Task_id": 4,
# #             "Slice_id": 1,
# #             "Similarity": 0.38485130344611335,
# #             "Delay": 0.23721782919433831,
# #             "S-SE": 0.03848513034461133
# #         },
# #         {
# #             "Task_id": 5,
# #             "Slice_id": 0,
# #             "Similarity": 0.8840779480544037,
# #             "Delay": 0.14151457155662675,
# #             "S-SE": 0.08840779480544037
# #         },
# #         {
# #             "Task_id": 6,
# #             "Slice_id": 1,
# #             "Similarity": 0.8401594133754673,
# #             "Delay": 0.23721782919433831,
# #             "S-SE": 0.08401594133754672
# #         },
# #         {
# #             "Task_id": 7,
# #             "Slice_id": 0,
# #             "Similarity": 0.4855948808727665,
# #             "Delay": 0.14151457155662675,
# #             "S-SE": 0.04855948808727665
# #         },
# #         {
# #             "Task_id": 8,
# #             "Slice_id": 0,
# #             "Similarity": 0.48545957625425956,
# #             "Delay": 0.14151457155662675,
# #             "S-SE": 0.048545957625425955
# #         },
# #         {
# #             "Task_id": 9,
# #             "Slice_id": 1,
# #             "Similarity": 0.8405008745116087,
# #             "Delay": 0.23721782919433831,
# #             "S-SE": 0.08405008745116087
# #         },
# #         {
# #             "Task_id": 10,
# #             "Slice_id": 0,
# #             "Similarity": 0.48359569993575907,
# #             "Delay": 0.14151457155662675,
# #             "S-SE": 0.04835956999357591
# #         },
# #         {
# #             "Task_id": 11,
# #             "Slice_id": 0,
# #             "Similarity": 0.4860893193384133,
# #             "Delay": 0.14151457155662675,
# #             "S-SE": 0.04860893193384133
# #         },
# #         {
# #             "Task_id": 12,
# #             "Slice_id": 2,
# #             "Similarity": 0.798569126972278,
# #             "Delay": 0.12962476504740103,
# #             "S-SE": 0.0798569126972278
# #         },
# #         {
# #             "Task_id": 13,
# #             "Slice_id": 2,
# #             "Similarity": 0.8000329862029777,
# #             "Delay": 0.12962476504740103,
# #             "S-SE": 0.08000329862029777
# #         },
# #         {
# #             "Task_id": 14,
# #             "Slice_id": 1,
# #             "Similarity": 0.5898841101455373,
# #             "Delay": 0.23721782919433831,
# #             "S-SE": 0.05898841101455373
# #         }
# #     ]

# # sem 10 task
# # [
# #         {
# #             "Task_id": 0,
# #             "Slice_id": 0,
# #             "Similarity": 0.8853138881132943,
# #             "Delay": 0.13430387153044052,
# #             "S-SE": 0.08853138881132942
# #         },
# #         {
# #             "Task_id": 1,
# #             "Slice_id": 0,
# #             "Similarity": 0.8859292990800323,
# #             "Delay": 0.13430387153044052,
# #             "S-SE": 0.08859292990800323
# #         },
# #         {
# #             "Task_id": 2,
# #             "Slice_id": 0,
# #             "Similarity": 0.8850417059959321,
# #             "Delay": 0.13430387153044052,
# #             "S-SE": 0.08850417059959322
# #         },
# #         {
# #             "Task_id": 3,
# #             "Slice_id": 0,
# #             "Similarity": 0.885005713983633,
# #             "Delay": 0.13430387153044052,
# #             "S-SE": 0.0885005713983633
# #         },
# #         {
# #             "Task_id": 4,
# #             "Slice_id": 1,
# #             "Similarity": 0.8436104253836483,
# #             "Delay": 0.12375542526711704,
# #             "S-SE": 0.08436104253836482
# #         },
# #         {
# #             "Task_id": 5,
# #             "Slice_id": 1,
# #             "Similarity": 0.8435309851499875,
# #             "Delay": 0.12375542526711704,
# #             "S-SE": 0.08435309851499875
# #         },
# #         {
# #             "Task_id": 6,
# #             "Slice_id": 1,
# #             "Similarity": 0.8420535699118967,
# #             "Delay": 0.12375542526711704,
# #             "S-SE": 0.08420535699118967
# #         },
# #         {
# #             "Task_id": 7,
# #             "Slice_id": 2,
# #             "Similarity": 0.7962983584512068,
# #             "Delay": 0.12092249725934329,
# #             "S-SE": 0.07962983584512068
# #         },
# #         {
# #             "Task_id": 8,
# #             "Slice_id": 2,
# #             "Similarity": 0.7960937525750229,
# #             "Delay": 0.12092249725934329,
# #             "S-SE": 0.0796093752575023
# #         },
# #         {
# #             "Task_id": 9,
# #             "Slice_id": 2,
# #             "Similarity": 0.7967521275160606,
# #             "Delay": 0.12092249725934329,
# #             "S-SE": 0.07967521275160606
# #         }
# #     ]


# #net slice 10 task
# # [
# #         {
# #             "Task_id": 0,
# #             "Slice_id": 0,
# #             "Similarity": 0.885219185049631,
# #             "Delay": 0.11794448957203414,
# #             "S-SE": 0.0885219185049631
# #         },
# #         {
# #             "Task_id": 1,
# #             "Slice_id": 1,
# #             "Similarity": 0.38662481607550153,
# #             "Delay": 0.1627177144144483,
# #             "S-SE": 0.038662481607550155
# #         },
# #         {
# #             "Task_id": 2,
# #             "Slice_id": 2,
# #             "Similarity": 0.33548246931638626,
# #             "Delay": 0.12133748033969877,
# #             "S-SE": 0.033548246931638624
# #         },
# #         {
# #             "Task_id": 3,
# #             "Slice_id": 0,
# #             "Similarity": 0.884506826074097,
# #             "Delay": 0.11794448957203414,
# #             "S-SE": 0.08845068260740971
# #         },
# #         {
# #             "Task_id": 4,
# #             "Slice_id": 0,
# #             "Similarity": 0.4823155788801496,
# #             "Delay": 0.11794448957203414,
# #             "S-SE": 0.04823155788801496
# #         },
# #         {
# #             "Task_id": 5,
# #             "Slice_id": 0,
# #             "Similarity": 0.48496440559047893,
# #             "Delay": 0.11794448957203414,
# #             "S-SE": 0.04849644055904789
# #         },
# #         {
# #             "Task_id": 6,
# #             "Slice_id": 1,
# #             "Similarity": 0.8415580803150994,
# #             "Delay": 0.1627177144144483,
# #             "S-SE": 0.08415580803150993
# #         },
# #         {
# #             "Task_id": 7,
# #             "Slice_id": 2,
# #             "Similarity": 0.7992635892161495,
# #             "Delay": 0.12133748033969877,
# #             "S-SE": 0.07992635892161495
# #         },
# #         {
# #             "Task_id": 8,
# #             "Slice_id": 0,
# #             "Similarity": 0.4826838087905627,
# #             "Delay": 0.11794448957203414,
# #             "S-SE": 0.04826838087905627
# #         },
# #         {
# #             "Task_id": 9,
# #             "Slice_id": 0,
# #             "Similarity": 0.4842570537864607,
# #             "Delay": 0.11794448957203414,
# #             "S-SE": 0.04842570537864607
# #         }
# #     ]




import json

with open("./Records/netslice/SS/fitSNR/pso_netslice_random_SS_fitSNR_20250123_134350/pso_netslice_random_SS_fitSNR_20250123_134350.json", "r", encoding="utf-8") as file:
    json_data = json.load(file)  # 解析 JSON 数据为 Python 对象（列表或字典）
        

if isinstance(json_data, list):
    # 初始化两个累加器
    sum_task_0 = 0.0
    sum_task_1 = 0.0
    sum_task_2 = 0.0
    sum_task_3 = 0.0
    sum_task_4 = 0.0
    sum_task_5 = 0.0
    sum_task_6 = 0.0
    sum_task_7 = 0.0
    sum_task_8 = 0.0
    sum_task_9 = 0.0

    sum_0to6=[]
    sum_7to9=[]
    final_value_0_to_6 =[]
    final_value_7_to_9 =[]
    print("json_data的长度是",len(json_data))

    # 遍历数据
    for item in json_data:
        for dict in item:
            
            task_id = dict["Task_id"]
            similarity = dict["Similarity"]
            delay = dict["Delay"]

            if  task_id==0:
               
                sum_task_0 += similarity
                print("task_id是0，当前相似度是",similarity)
            elif task_id==1:
               
                sum_task_1 += similarity
            elif task_id==2:
                
                sum_task_2 += similarity
            elif task_id==3:
             
                sum_task_3 += similarity
            elif task_id==4:
               
                sum_task_4 += similarity
            elif task_id==5:
             
                sum_task_5 += similarity
            elif task_id==6:
               
                sum_task_6 += similarity
            elif task_id==7:
              
                sum_task_7 += similarity
            elif task_id==8:
              
                sum_task_8 += similarity
            elif task_id==9:
               
                sum_task_9 += similarity










    sum_0to6.append(sum_task_0)
    sum_0to6.append(sum_task_1)
    sum_0to6.append(sum_task_2)
    sum_0to6.append(sum_task_3)
    sum_0to6.append(sum_task_4)
    sum_0to6.append(sum_task_5)
    sum_0to6.append(sum_task_6)
    sum_7to9.append(sum_task_7)
    sum_7to9.append(sum_task_8)
    sum_7to9.append(sum_task_9)
 

    print("前六个任务的值总的分别是",sum_0to6)
                
    print("后三个任务的值总的分别是",sum_7to9)
    # 计算最终值

    mean0 = sum_task_0/len(json_data)
    mean1 = sum_task_1/len(json_data)
    mean2 = sum_task_2/len(json_data)
    mean3 = sum_task_3/len(json_data)
    mean4 = sum_task_4/len(json_data)
    mean5 = sum_task_5/len(json_data)
    mean6 = sum_task_6/len(json_data)
    mean7 = sum_task_7/len(json_data)
    mean8 = sum_task_8/len(json_data)
    mean9 = sum_task_9/len(json_data)
    # mean10 = sum_task_10/5
    # mean11 = sum_task_11/5
    # mean12 = sum_task_12/5
    # mean13 = sum_task_13/5
    # mean14 = sum_task_14/5

    print("前六个任务的平均值分别是",mean0,mean1,mean2)
    print("后三个任务的平均值分别是",mean3,mean4)
    # 输出结果

    final_highfidelity = (mean0+mean1+mean2+mean3+mean4+mean5+mean6)/7
    final_lowlatency = (mean7+mean8+mean9)/3
    final_total = (mean0+mean1+mean2+mean3+mean4+mean5+mean6+mean7+mean8+mean9+mean9)/10
    print("最终高保真值为",final_highfidelity)
    print("最终低延迟值为",final_lowlatency)
    print("最终总体值为",final_total)

else:
    print("错误：JSON 数据不是一个列表。")


    
# import json

# # 假设你的JSON文件名为data.json
# with open('./Records/netslice/SS/fitSNR/pso_netslice_random_SS_fitSNR_20250127_211342/pso_netslice_random_SS_fitSNR_20250127_211342.json', 'r') as file:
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


# sem 15task
# [
#         {
#             "Task_id": 0,
#             "Slice_id": 0,
#             "Similarity": 0.8832977113122428,
#             "Delay": 0.2582518387971972,
#             "S-SE": 0.08832977113122428
#         },
#         {
#             "Task_id": 1,
#             "Slice_id": 0,
#             "Similarity": 0.8832928818310739,
#             "Delay": 0.2582518387971972,
#             "S-SE": 0.0883292881831074
#         },
#         {
#             "Task_id": 2,
#             "Slice_id": 0,
#             "Similarity": 0.8834943092676052,
#             "Delay": 0.2582518387971972,
#             "S-SE": 0.08834943092676052
#         },
#         {
#             "Task_id": 3,
#             "Slice_id": 0,
#             "Similarity": 0.8827597611774552,
#             "Delay": 0.2582518387971972,
#             "S-SE": 0.08827597611774553
#         },
#         {
#             "Task_id": 4,
#             "Slice_id": 0,
#             "Similarity": 0.8821770216331862,
#             "Delay": 0.2582518387971972,
#             "S-SE": 0.08821770216331862
#         },
#         {
#             "Task_id": 5,
#             "Slice_id": 0,
#             "Similarity": 0.8834973399915665,
#             "Delay": 0.2582518387971972,
#             "S-SE": 0.08834973399915666
#         },
#         {
#             "Task_id": 6,
#             "Slice_id": 1,
#             "Similarity": 0.8376945327795721,
#             "Delay": 0.4091406295726467,
#             "S-SE": 0.0837694532779572
#         },
#         {
#             "Task_id": 7,
#             "Slice_id": 1,
#             "Similarity": 0.8400053153674295,
#             "Delay": 0.4091406295726467,
#             "S-SE": 0.08400053153674295
#         },
#         {
#             "Task_id": 8,
#             "Slice_id": 1,
#             "Similarity": 0.838309803895854,
#             "Delay": 0.4091406295726467,
#             "S-SE": 0.08383098038958539
#         },
#         {
#             "Task_id": 9,
#             "Slice_id": 1,
#             "Similarity": 0.8386451580862146,
#             "Delay": 0.4091406295726467,
#             "S-SE": 0.08386451580862146
#         },
#         {
#             "Task_id": 10,
#             "Slice_id": 1,
#             "Similarity": 0.8387883554669894,
#             "Delay": 0.4091406295726467,
#             "S-SE": 0.08387883554669893
#         },
#         {
#             "Task_id": 11,
#             "Slice_id": 2,
#             "Similarity": 0.7988664469380974,
#             "Delay": 0.08435101698459681,
#             "S-SE": 0.07988664469380974
#         },
#         {
#             "Task_id": 12,
#             "Slice_id": 2,
#             "Similarity": 0.800430424419658,
#             "Delay": 0.08435101698459681,
#             "S-SE": 0.08004304244196579
#         },
#         {
#             "Task_id": 13,
#             "Slice_id": 2,
#             "Similarity": 0.7979564673896096,
#             "Delay": 0.08435101698459681,
#             "S-SE": 0.07979564673896096
#         },
#         {
#             "Task_id": 14,
#             "Slice_id": 2,
#             "Similarity": 0.7973127662413138,
#             "Delay": 0.08435101698459681,
#             "S-SE": 0.07973127662413138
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

# net slice 15task
# [
#         {
#             "Task_id": 0,
#             "Slice_id": 1,
#             "Similarity": 0.3829520314259621,
#             "Delay": 0.23721782919433831,
#             "S-SE": 0.03829520314259621
#         },
#         {
#             "Task_id": 1,
#             "Slice_id": 0,
#             "Similarity": 0.8829108430759384,
#             "Delay": 0.14151457155662675,
#             "S-SE": 0.08829108430759383
#         },
#         {
#             "Task_id": 2,
#             "Slice_id": 0,
#             "Similarity": 0.8841695590144009,
#             "Delay": 0.14151457155662675,
#             "S-SE": 0.08841695590144008
#         },
#         {
#             "Task_id": 3,
#             "Slice_id": 1,
#             "Similarity": 0.3878547277901191,
#             "Delay": 0.23721782919433831,
#             "S-SE": 0.03878547277901191
#         },
#         {
#             "Task_id": 4,
#             "Slice_id": 1,
#             "Similarity": 0.38485130344611335,
#             "Delay": 0.23721782919433831,
#             "S-SE": 0.03848513034461133
#         },
#         {
#             "Task_id": 5,
#             "Slice_id": 0,
#             "Similarity": 0.8840779480544037,
#             "Delay": 0.14151457155662675,
#             "S-SE": 0.08840779480544037
#         },
#         {
#             "Task_id": 6,
#             "Slice_id": 1,
#             "Similarity": 0.8401594133754673,
#             "Delay": 0.23721782919433831,
#             "S-SE": 0.08401594133754672
#         },
#         {
#             "Task_id": 7,
#             "Slice_id": 0,
#             "Similarity": 0.4855948808727665,
#             "Delay": 0.14151457155662675,
#             "S-SE": 0.04855948808727665
#         },
#         {
#             "Task_id": 8,
#             "Slice_id": 0,
#             "Similarity": 0.48545957625425956,
#             "Delay": 0.14151457155662675,
#             "S-SE": 0.048545957625425955
#         },
#         {
#             "Task_id": 9,
#             "Slice_id": 1,
#             "Similarity": 0.8405008745116087,
#             "Delay": 0.23721782919433831,
#             "S-SE": 0.08405008745116087
#         },
#         {
#             "Task_id": 10,
#             "Slice_id": 0,
#             "Similarity": 0.48359569993575907,
#             "Delay": 0.14151457155662675,
#             "S-SE": 0.04835956999357591
#         },
#         {
#             "Task_id": 11,
#             "Slice_id": 0,
#             "Similarity": 0.4860893193384133,
#             "Delay": 0.14151457155662675,
#             "S-SE": 0.04860893193384133
#         },
#         {
#             "Task_id": 12,
#             "Slice_id": 2,
#             "Similarity": 0.798569126972278,
#             "Delay": 0.12962476504740103,
#             "S-SE": 0.0798569126972278
#         },
#         {
#             "Task_id": 13,
#             "Slice_id": 2,
#             "Similarity": 0.8000329862029777,
#             "Delay": 0.12962476504740103,
#             "S-SE": 0.08000329862029777
#         },
#         {
#             "Task_id": 14,
#             "Slice_id": 1,
#             "Similarity": 0.5898841101455373,
#             "Delay": 0.23721782919433831,
#             "S-SE": 0.05898841101455373
#         }
#     ]

# sem 10 task
# [
#         {
#             "Task_id": 0,
#             "Slice_id": 0,
#             "Similarity": 0.8853138881132943,
#             "Delay": 0.13430387153044052,
#             "S-SE": 0.08853138881132942
#         },
#         {
#             "Task_id": 1,
#             "Slice_id": 0,
#             "Similarity": 0.8859292990800323,
#             "Delay": 0.13430387153044052,
#             "S-SE": 0.08859292990800323
#         },
#         {
#             "Task_id": 2,
#             "Slice_id": 0,
#             "Similarity": 0.8850417059959321,
#             "Delay": 0.13430387153044052,
#             "S-SE": 0.08850417059959322
#         },
#         {
#             "Task_id": 3,
#             "Slice_id": 0,
#             "Similarity": 0.885005713983633,
#             "Delay": 0.13430387153044052,
#             "S-SE": 0.0885005713983633
#         },
#         {
#             "Task_id": 4,
#             "Slice_id": 1,
#             "Similarity": 0.8436104253836483,
#             "Delay": 0.12375542526711704,
#             "S-SE": 0.08436104253836482
#         },
#         {
#             "Task_id": 5,
#             "Slice_id": 1,
#             "Similarity": 0.8435309851499875,
#             "Delay": 0.12375542526711704,
#             "S-SE": 0.08435309851499875
#         },
#         {
#             "Task_id": 6,
#             "Slice_id": 1,
#             "Similarity": 0.8420535699118967,
#             "Delay": 0.12375542526711704,
#             "S-SE": 0.08420535699118967
#         },
#         {
#             "Task_id": 7,
#             "Slice_id": 2,
#             "Similarity": 0.7962983584512068,
#             "Delay": 0.12092249725934329,
#             "S-SE": 0.07962983584512068
#         },
#         {
#             "Task_id": 8,
#             "Slice_id": 2,
#             "Similarity": 0.7960937525750229,
#             "Delay": 0.12092249725934329,
#             "S-SE": 0.0796093752575023
#         },
#         {
#             "Task_id": 9,
#             "Slice_id": 2,
#             "Similarity": 0.7967521275160606,
#             "Delay": 0.12092249725934329,
#             "S-SE": 0.07967521275160606
#         }
#     ]


#net slice 10 task
# [
#         {
#             "Task_id": 0,
#             "Slice_id": 0,
#             "Similarity": 0.885219185049631,
#             "Delay": 0.11794448957203414,
#             "S-SE": 0.0885219185049631
#         },
#         {
#             "Task_id": 1,
#             "Slice_id": 1,
#             "Similarity": 0.38662481607550153,
#             "Delay": 0.1627177144144483,
#             "S-SE": 0.038662481607550155
#         },
#         {
#             "Task_id": 2,
#             "Slice_id": 2,
#             "Similarity": 0.33548246931638626,
#             "Delay": 0.12133748033969877,
#             "S-SE": 0.033548246931638624
#         },
#         {
#             "Task_id": 3,
#             "Slice_id": 0,
#             "Similarity": 0.884506826074097,
#             "Delay": 0.11794448957203414,
#             "S-SE": 0.08845068260740971
#         },
#         {
#             "Task_id": 4,
#             "Slice_id": 0,
#             "Similarity": 0.4823155788801496,
#             "Delay": 0.11794448957203414,
#             "S-SE": 0.04823155788801496
#         },
#         {
#             "Task_id": 5,
#             "Slice_id": 0,
#             "Similarity": 0.48496440559047893,
#             "Delay": 0.11794448957203414,
#             "S-SE": 0.04849644055904789
#         },
#         {
#             "Task_id": 6,
#             "Slice_id": 1,
#             "Similarity": 0.8415580803150994,
#             "Delay": 0.1627177144144483,
#             "S-SE": 0.08415580803150993
#         },
#         {
#             "Task_id": 7,
#             "Slice_id": 2,
#             "Similarity": 0.7992635892161495,
#             "Delay": 0.12133748033969877,
#             "S-SE": 0.07992635892161495
#         },
#         {
#             "Task_id": 8,
#             "Slice_id": 0,
#             "Similarity": 0.4826838087905627,
#             "Delay": 0.11794448957203414,
#             "S-SE": 0.04826838087905627
#         },
#         {
#             "Task_id": 9,
#             "Slice_id": 0,
#             "Similarity": 0.4842570537864607,
#             "Delay": 0.11794448957203414,
#             "S-SE": 0.04842570537864607
#         }
#     ]