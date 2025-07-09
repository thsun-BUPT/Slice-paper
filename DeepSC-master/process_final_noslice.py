


# import json

# # 从文件加载 JSON 数据

# with open("./Records/noslice/SS/fitSNR/no_slice_random_SS_20250127_030509/no_slice_random_SS_20250127_030509.json", "r", encoding="utf-8") as file:
#      json_data = json.load(file)  # 解析 JSON 数据为 Python 对象（列表或字典）
# # -6dB ./Records/noslice/SS/fitSNR/no_slice_random_SS_20250121_000150/no_slice_random_SS_20250121_000150.json
# # -3dB ./Records/noslice/SS/fitSNR/no_slice_random_SS_20250121_000019/no_slice_random_SS_20250121_000019.json
# # 0dB  ./Records/noslice/SS/fitSNR/no_slice_random_SS_20250120_235907/no_slice_random_SS_20250120_235907.json
# # 3dB  ./Records/noslice/SS/fitSNR/no_slice_random_SS_20250120_235810/no_slice_random_SS_20250120_235810.json
# # 6dB  ./Records/noslice/SS/fitSNR/no_slice_random_SS_20250120_235649/no_slice_random_SS_20250120_235649.json
# # 9dB  ./Records/noslice/SS/fitSNR/no_slice_random_SS_20250120_235535/no_slice_random_SS_20250120_235535.json
# # 12dB ./Records/noslice/SS/fitSNR/no_slice_random_SS_20250120_235301/no_slice_random_SS_20250120_235301.json

# # 确保 data 是一个列表
# if isinstance(json_data, list):
#     # 初始化两个累加器
#     sum_task_0 = 0.0
#     sum_task_1 = 0.0
#     sum_task_2 = 0.0
#     sum_task_3 = 0.0
#     sum_task_4 = 0.0
#     sum_task_5 = 0.0
#     sum_task_6 = 0.0
#     sum_task_7 = 0.0
#     sum_task_8 = 0.0
#     sum_task_9 = 0.0
#     # sum_task_10 = 0.0
#     # sum_task_11 = 0.0
#     # sum_task_12 = 0.0
#     # sum_task_13 = 0.0
#     # sum_task_14 = 0.0
#     sum_0to6=[]
#     sum_7to9=[]
#     final_value_0_to_6 =[]
#     final_value_7_to_9 =[]

#     # 遍历数据
#     for item in json_data:
#         for dict in item:
            
#             task_id = dict["Task_id"]
#             similarity = dict["Similarity"]
#             delay = dict["Delay"]

#             if  task_id==0:
               
#                 sum_task_0 += similarity
#             elif task_id==1:
               
#                 sum_task_1 += similarity
#             elif task_id==2:
                
#                 sum_task_2 += similarity
#             elif task_id==3:
             
#                 sum_task_3 += similarity
#             elif task_id==4:
               
#                 sum_task_4 += similarity
#             elif task_id==5:
             
#                 sum_task_5 += similarity
#             elif task_id==6:
               
#                 sum_task_6 += similarity
#             elif task_id==7:
              
#                 sum_task_7 += similarity
#             elif task_id==8:
              
#                 sum_task_8 += similarity
#             elif task_id==9:
               
#                 sum_task_9 += similarity




#             # elif task_id==10:
#             #     if delay <=0.13:
#             #         sum_task_10 += similarity
#             #     else:
#             #         sum_task_10 += 0
#             # elif task_id==11:
#             #     if delay <=0.13:
#             #         sum_task_11 += similarity
#             #     else:
#             #         sum_task_11 += 0
#             # elif task_id==12:
#             #     if delay <=0.13:
#             #         sum_task_12 += similarity
#             #     else:
#             #         sum_task_12 += 0
#             # elif task_id==13:
#             #     if delay <=0.13:
#             #         sum_task_13 += similarity
#             #     else:
#             #         sum_task_13 += 0
#             # elif task_id==14:
#             #     if delay <=0.13:
#             #         sum_task_14 += similarity
#             #     else:
#             #         sum_task_14 += 0
              














#     sum_0to6.append(sum_task_0)
#     sum_0to6.append(sum_task_1)
#     sum_0to6.append(sum_task_2)
#     sum_0to6.append(sum_task_3)
#     sum_0to6.append(sum_task_4)
#     sum_0to6.append(sum_task_5)
#     sum_0to6.append(sum_task_6)
#     sum_7to9.append(sum_task_7)
#     sum_7to9.append(sum_task_8)
#     sum_7to9.append(sum_task_9)
#     # sum_7to9.append(sum_task_10)
#     # sum_7to9.append(sum_task_11)
#     # sum_7to9.append(sum_task_12)
#     # sum_7to9.append(sum_task_13)
#     # sum_7to9.append(sum_task_14)
#     print("前六个任务的值总的分别是",sum_0to6)
                
#     print("后三个任务的值总的分别是",sum_7to9)
#     # 计算最终值

#     mean0 = sum_task_0/5
#     mean1 = sum_task_1/5
#     mean2 = sum_task_2/5
#     mean3 = sum_task_3/5
#     mean4 = sum_task_4/5
#     mean5 = sum_task_5/5
#     mean6 = sum_task_6/5
#     mean7 = sum_task_7/5
#     mean8 = sum_task_8/5
#     mean9 = sum_task_9/5
#     # mean10 = sum_task_10/5
#     # mean11 = sum_task_11/5
#     # mean12 = sum_task_12/5
#     # mean13 = sum_task_13/5
#     # mean14 = sum_task_14/5

#     print("前六个任务的平均值分别是",mean0,mean1,mean2)
#     print("后三个任务的平均值分别是",mean3,mean4)
#     # 输出结果

#     final_highfidelity = (mean0+mean1+mean2+mean3+mean4+mean5+mean6)/7
#     final_lowlatency = (mean7+mean8+mean9)/3
#     final_total = (mean0+mean1+mean2+mean3+mean4+mean5+mean6+mean7+mean8+mean9+mean9)/10
#     print("最终高保真值为",final_highfidelity)
#     print("最终低延迟值为",final_lowlatency)
#     print("最终总体值为",final_total)

# else:
#     print("错误：JSON 数据不是一个列表。")








#5task
#置0
# 前六个任务的值总的分别是 [2.640938779326247, 0.8806587275652287, 0.0]
# 后三个任务的值总的分别是 [0.0, 0.0]
# 前六个任务的平均值分别是 0.5281877558652494 0.17613174551304572 0.0
# 后三个任务的平均值分别是 0.0 0.0
# 最终高保真值为 0.23477316712609833
# 最终低延迟值为 0.0
# 最终总体值为 0.140863900275659
#delay 0.18496441646087874

#不置0
# 前六个任务的值总的分别是 [3.4060627465852646, 2.2953077687629158, 2.503377303013637]
# 后三个任务的值总的分别是 [3.8727596881569624, 3.165713610018226]
# 前六个任务的平均值分别是 0.6812125493170529 0.4590615537525832 0.5006754606027274
# 后三个任务的平均值分别是 0.7745519376313925 0.6331427220036452
# 最终高保真值为 0.5469831878907878
# 最终低延迟值为 0.7038473298175189
# 最终总体值为 0.6097288446614801
#delay 0.18496441646087874


# 10task
# 不置0
# 前六个任务的值总的分别是 [2.289454917329701, 2.867327202816226, 2.3355199626576297, 2.2930155797877685, 3.5189648580070823, 2.5443369661318207, 3.161951028752288]
# 后三个任务的值总的分别是 [3.159991391245431, 3.2613567228380598, 2.642082944691154]
# 前六个任务的平均值分别是 0.45789098346594026 0.5734654405632452 0.46710399253152596
# 后三个任务的平均值分别是 0.4586031159575537 0.7037929716014164
# 最终高保真值为 0.5431591575852147
# 最终低延迟值为 0.6042287372516429
# 最终总体值为 0.5614800314851431

# 置0
# 前六个任务的值总的分别是 [0.8788941249640295, 1.7623413546510722, 0.8808411209597418, 0.8802319658587345, 2.5054823266020034, 0.0, 1.6704779058332393]
# 后三个任务的值总的分别是 [0.0, 0.0, 0.0]
# 前六个任务的平均值分别是 0.1757788249928059 0.35246827093021443 0.17616822419194836
# 后三个任务的平均值分别是 0.17604639317174692 0.5010964653204006
# 最终高保真值为 0.24509339425339485
# 最终低延迟值为 0.0
# 最终总体值为 0.1715653759773764
#delay 0.18496441646087874

#15task
# 不置0
# 前六个任务的值总的分别是 [3.3674336137871794, 3.3683968848180466, 2.7860413257404426, 2.8320368785478776, 3.40500929311585, 2.333539762256943, 2.902371462976508, 3.213728922667, 2.8172894921765455]
# 后三个任务的值总的分别是 [3.1670842604482163, 3.4757428063371307, 3.0414630907543447, 2.944400464001731, 3.064242087213502, 2.950022894187544]
# 前六个任务的平均值分别是 0.6734867227574359 0.6736793769636094 0.5572082651480885
# 后三个任务的平均值分别是 0.5664073757095756 0.68100185862317
# 最终高保真值为 0.6005743919130309
# 最终低延迟值为 0.6214318534314156
# 最终总体值为 0.6511451666596942
# delay 0.18496441646087874



# 置0
# 前六个任务的值总的分别是 [2.6400438631932097, 2.6395392830477142, 1.7591999686895963, 1.7619621625173412, 2.6422059103842486, 0.879852364108594, 0.8356844793062251, 1.6718435986451232, 0.8374822201028782]
# 后三个任务的值总的分别是 [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
# 前六个任务的平均值分别是 0.528008772638642 0.5279078566095429 0.35183999373791924
# 后三个任务的平均值分别是 0.35239243250346824 0.5284411820768498
# 最终高保真值为 0.34817364111099847
# 最终低延迟值为 0.0
# 最终总体值为 0.20890418466659907



# def cal(x,y,z):
#     kpi_highfidelty=1.2*x+y-0.8*z
#     kpi_lowlatency=0.8*x+y-1.2*z
#     # print("高保真值为",kpi_highfidelty)
#     # print("低延迟值为",kpi_lowlatency)
#     return kpi_highfidelty,kpi_lowlatency

# if __name__=="__main__":

   
#     SS_15task_no=0.6214318534314156
#     SSE_15task_no=0.06214318534314156
#     delay_15task_no=0.18496441646087874
#     high,low =cal(SS_15task_no,SSE_15task_no,delay_15task_no)
#     print("高保真kpi是",high)
#     print("低延迟kpi是",low)





import json

# 从文件加载 JSON 数据

with open("./Records/semanslice/SS/fitSNR/pso_semanslice_SS_fitSNR_20250126_035522/pso_semanslice_SS_fitSNR_20250126_035522.json", "r", encoding="utf-8") as file:
     json_data = json.load(file)  # 解析 JSON 数据为 Python 对象（列表或字典）
# -6dB ./Records/noslice/SS/fitSNR/no_slice_random_SS_20250121_000150/no_slice_random_SS_20250121_000150.json
# -3dB ./Records/noslice/SS/fitSNR/no_slice_random_SS_20250121_000019/no_slice_random_SS_20250121_000019.json
# 0dB  ./Records/noslice/SS/fitSNR/no_slice_random_SS_20250120_235907/no_slice_random_SS_20250120_235907.json
# 3dB  ./Records/noslice/SS/fitSNR/no_slice_random_SS_20250120_235810/no_slice_random_SS_20250120_235810.json
# 6dB  ./Records/noslice/SS/fitSNR/no_slice_random_SS_20250120_235649/no_slice_random_SS_20250120_235649.json
# 9dB  ./Records/noslice/SS/fitSNR/no_slice_random_SS_20250120_235535/no_slice_random_SS_20250120_235535.json
# 12dB ./Records/noslice/SS/fitSNR/no_slice_random_SS_20250120_235301/no_slice_random_SS_20250120_235301.json

# 确保 data 是一个列表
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

    mean0 = sum_task_0/25
    mean1 = sum_task_1/25
    mean2 = sum_task_2/25
    mean3 = sum_task_3/25
    mean4 = sum_task_4/25
    mean5 = sum_task_5/25
    mean6 = sum_task_6/25
    mean7 = sum_task_7/25
    mean8 = sum_task_8/25
    mean9 = sum_task_9/25
    # mean10 = sum_task_10/5
    # mean11 = sum_task_11/5
    # mean12 = sum_task_12/5
    # mean13 = sum_task_13/5
    # mean14 = sum_task_14/5

    print("前六个任务的平均值分别是",mean0,mean1,mean2,mean3,mean4,mean5,mean6)
    print("后三个任务的平均值分别是",mean7,mean8,mean9)
    # 输出结果

    final_highfidelity = (mean0+mean1+mean2+mean3+mean4+mean5+mean6)/7
    final_lowlatency = (mean7+mean8+mean9)/3
    final_total = (mean0+mean1+mean2+mean3+mean4+mean5+mean6+mean7+mean8+mean9+mean9)/10
    print("最终高保真值为",final_highfidelity)
    print("最终低延迟值为",final_lowlatency)
    print("最终总体值为",final_total)

else:
    print("错误：JSON 数据不是一个列表。")

