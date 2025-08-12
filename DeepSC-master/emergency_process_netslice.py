
# -*- coding: utf-8 -*-
"""
@Time ： 2023/3/31 
@Author ：Witty
@File ：pso.py
"""
#在给定 SNR 的条件下，通过 PSO 算法找到一组功率和带宽的语义切片资源分配方案，使得所有任务的适应度达到最佳值。


import sys
import os
import time
import json
 
class Logger(object):
    def __init__(self, filename):
        self.terminal = sys.stdout
        self.log = open(filename, "a", encoding='utf-8')  
 
    def write(self, message):
        # 过滤掉包含 "searching:" 的行，并剔除空行
        if "searching:" not in message.strip():
            if message.strip():  # 只写入非空内容
                self.terminal.write(message)
                self.log.write(message)
        # self.terminal.write(message)
        # self.log.write(message)
 
    def flush(self):
        pass
 
    def close(self):
        self.log.close()
 

script_name = os.path.splitext(os.path.basename(__file__))[0]
start_time = time.strftime("%Y%m%d_%H%M%S", time.localtime())
log_dir = f"./Records/netslice/SS/new_simulation_0809/{script_name}_{start_time}/"
if not os.path.exists(log_dir):
    os.makedirs(log_dir)  # 如果目录不存在，则创建它
log_filename = os.path.join(log_dir, f"{script_name}_{start_time}.log")

# 创建 Logger 实例，并将 sys.stdout 重定向到它
sys.stdout = Logger(log_filename)


import math
import random
from tqdm import tqdm
import numpy as np
import matplotlib.pyplot as plt
import pylab as mpl
mpl.rcParams['font.sans-serif'] = ['SimHei'] # 指定默认字体
#公式：x(t+1) = w* x(t)+c1*r1*(pbest-x(t))+c2*r2*(gbest-x(t))   w:自身权重因子 c1,c2:学习因子  r1,r2:随机数
from emergency_SS_5TASK_netslice import main_compute,main_compute_after
np.random.seed(4)
random.seed(4)

class PSO:
    def __init__(self, dimension, time, size, low, up, v_low, v_high,target_snr):
        # 初始化
        self.dimension = dimension  # 变量个数
        self.time = time  # 迭代总代数
        self.gen = 0 # 计数，迭代次数
        self.size = size  # 种群大小,粒子个数
        self.bound = []  # 变量的约束范围
        self.bound.append(low) #形状为(2,2)
        self.bound.append(up) #形状为(2,2) 
        #x1的范围为[0,0.6] x2的范围为[0.5,1]
        self.v_low = v_low #速度的下界
        self.v_high = v_high
       # self.x = np.zeros((self.size, self.dimension))  # 所有粒子的位置
        self.x = np.random.uniform(0.01, 0.9, (self.size, self.dimension))
        self.v = np.zeros((self.size, self.dimension))  # 所有粒子的速度
       # self.p_best = np.zeros((self.size, self.dimension))  # 每个粒子最优的位置
        self.p_best = np.random.uniform(0.01, 0.9, (self.size, self.dimension))
       # self.g_best = np.zeros((1, self.dimension))[0]  # 全局最优的位置
        self.g_best = np.random.uniform(0.01, 0.9, self.dimension)
        self.p_best_fitness = np.zeros((self.size)) 
        self.g_best_fitness = 0
        self.best_eachslice=[]
        self.target_snr = target_snr  # 新增的目标SNR
        self.d = 3000  # 距离 (m)
        self.n0 = 10 ** (-114.45 / 10) * 1e-3  # 噪声密度转换为 W/Hz

        # 初始化第0代初始全局最优解
        for i in range(self.size): 
            for j in range(self.dimension):
                self.x[i][j] = random.uniform(self.bound[0][j], self.bound[1][j])#初始化每个粒子的位置 x1是0到0.6，x2是0.5到1
                self.v[i][j] = random.uniform(self.v_low, self.v_high) 
            self.p_best[i] = self.x[i] 
          
               
    # def fitness(self, x): #优化函数
    #     """
    #     个体适应值计算
    #     """
    #     snr_linear = 10 ** (self.target_snr / 10)
    #     for i in range(3):  # 假设有3个切片
    #         p = x[i]
    #         b = x[i + 3]

    #         if b > 0:
    #             required_power = snr_linear * b * 1e6 * (self.d ** 2) * self.n0
    #             if required_power <= P_total / 3:  # 每个切片的最大功率限制
    #                 x[i] = required_power
    #             else:
    #                 x[i] = P_total / 3  # 如果所需功率超过单个切片的最大功率限制，则重新分配
    #     # 确保总功率和总带宽不超过限制
    #     total_power = sum(x[:3])
    #     total_bandwidth = sum(x[3:])
        
    #     if total_power > P_total:
    #         for i in range(3):
    #             x[i] = x[i] * P_total / total_power

    #     if total_bandwidth > B_total:
    #         for i in range(3):
    #             x[i + 3] = x[i + 3] * B_total / total_bandwidth
        
    #     sum_ssimilarity,each,results= main_compute(x)
        
    #     return sum_ssimilarity,each,results

    def fitness(self, x): #优化函数
        """
        个体适应值计算
        """

        # 确保总功率和总带宽不超过限制
        total_power = sum(x[:3])
        total_bandwidth = sum(x[3:])
        
        if total_power > P_total:
            for i in range(3):
                x[i] = x[i] * P_total / total_power

        if total_bandwidth > B_total:
            for i in range(3):
                x[i + 3] = x[i + 3] * B_total / total_bandwidth
        
        sum_ssimilarity,each,results= main_compute(x)
        
        return sum_ssimilarity,each,results
        
 
    def update(self, size, c1, c2, w):
        for i in range(size):
            # 更新速度(核心公式) 公式：x(t+1) = w* x(t)+c1*r1*(pbest-x(t))+c2*r2*(gbest-x(t))   w:自身权重因子 c1,c2:学习因子  r1,r2:随机数
            self.v[i] = w * self.v[i] + c1 * random.uniform(0, 1) * (
                    self.p_best[i] - self.x[i]) + c2 * random.uniform(0, 1) * (self.g_best - self.x[i])
            # 速度限制
            for j in range(self.dimension):
                if self.v[i][j] < self.v_low:
                    self.v[i][j] = self.v_low
                if self.v[i][j] > self.v_high:
                    self.v[i][j] = self.v_high
            # 更新位置
            self.x[i] = self.x[i] + self.v[i]
            # 位置限制
            for j in range(self.dimension):
                if self.x[i][j] < self.bound[0][j]:
                    self.x[i][j] = self.bound[0][j]
                if self.x[i][j] > self.bound[1][j]:
                    self.x[i][j] = self.bound[1][j]

            # 计算当前粒子的适应度 更新p_best和g_best
            current_fitness,each_slice,ep_results = self.fitness(self.x[i])
            # 记录当前迭代的结果
            data_results[(self.size*self.gen)+i] = ep_results
            

            # 更新个体最佳解
            if current_fitness > self.p_best_fitness[i]:
                self.p_best[i] = self.x[i]
                self.p_best_fitness[i] = current_fitness
                #self.best_eachslice=each_slice
            # 检查并更新全局最佳解
            if current_fitness > self.g_best_fitness:
                self.g_best = self.x[i]
                self.g_best_fitness = current_fitness
                self.best_eachslice = each_slice

    def pso(self):
        best = []
        X1 = []
        X2 = []
        
        self.final_best = np.array([0.1,0.1,0.1,0.1,0.1,0.1]) #初始化全局最优解

        with tqdm(total=self.size * self.time) as percent:
            for gen in range(self.time):
                self.gen = gen
                c1 = 1.5 + np.sin(math.pi/2*(1-(2*gen/self.time))) # 学习因子
                c2 = 1.5 + np.sin(math.pi/2*((2*gen/self.time)-1))
                w = 1.6 - 1.2*gen/self.time# 自身权重因子
                print('\n --------当前为第{}次迭代------'.format(gen))
                self.update(self.size, c1 ,c2, w)
                percent.update(self.size)
                # current_g_best_fitness = self.fitness(self.g_best)
                # if current_g_best_fitness > self.fitness(self.final_best):
                self.final_best = self.g_best.copy()
                print('\n')
                print('\n 第{}次迭代,当前最佳位置：{}'.format(gen,self.final_best))
                temp = self.g_best_fitness
                print('\n 第{}次迭代,当前的最佳适应度：{}'.format(gen,temp))
                print('\n 第{}次迭代,当前最佳的每个切片的适应度：{}'.format(gen,self.best_eachslice))
                print('\n --------第{}次迭代结束------\n'.format(gen))
                best.append(temp)
                X1.append(self.final_best[0])
                X2.append(self.final_best[1])
                
            
        
        print("\n ----------------所有迭代结束---------------------------")
        print('\n 最终的最佳分配：{}'.format(self.final_best))
        print('\n 最终的最佳ssimilarity：{}'.format(self.g_best_fitness))
        print('\n 最终最佳的每个切片的ssimilarity：{}'.format(self.best_eachslice))


        t = [i for i in range(self.time)]
        plt.figure()
        plt.grid(ls='--')
        plt.plot(t, best, color='red', marker='.', ms=10)
        plt.rcParams['axes.unicode_minus'] = False
        plt.margins(0)
        plt.xlabel(u"迭代次数")  # X轴标签
        plt.ylabel(u"最大值")  # Y轴标签
        plt.title(u"迭代过程")  # 标题
        fig1_path = os.path.join(log_dir, 'PSO_最大值.png')
        plt.savefig(fig1_path)

        plt.figure()
        plt.grid(axis='both')
        plt.plot(t, X1, color='red', marker='.', ms=10)
        plt.rcParams['axes.unicode_minus'] = False
        plt.margins(0)
        plt.xlabel(u"迭代次数")  # X轴标签
        plt.ylabel(u"X1")  # Y轴标签
        plt.title(u"X1识别曲线")  # 标题
        fig2_path = os.path.join(log_dir, 'PSO_x1识别曲线.png')
        plt.savefig(fig2_path)
 
        plt.figure()
        plt.grid(axis='both')
        plt.plot(t, X2, color='red', marker='.', ms=10)
        plt.rcParams['axes.unicode_minus'] = False
        plt.margins(0)
        plt.xlabel(u"迭代次数")  # X轴标签
        plt.ylabel(u"X2")  # Y轴标签
        plt.title(u"X2识别曲线")  # 标题
        fig3_path = os.path.join(log_dir, 'PSO_x2识别曲线.png')
        plt.savefig(fig3_path)


class PSO_after:
    def __init__(self, dimension, time, size, low, up, v_low, v_high,target_snr):
        # 初始化
        self.dimension = dimension  # 变量个数
        self.time = time  # 迭代总代数
        self.gen = 0 # 计数，迭代次数
        self.size = size  # 种群大小,粒子个数
        self.bound = []  # 变量的约束范围
        self.bound.append(low) #形状为(2,2)
        self.bound.append(up) #形状为(2,2) 
        #x1的范围为[0,0.6] x2的范围为[0.5,1]
        self.v_low = v_low #速度的下界
        self.v_high = v_high
       # self.x = np.zeros((self.size, self.dimension))  # 所有粒子的位置
        self.x = np.random.uniform(0.01, 0.9, (self.size, self.dimension))
        self.v = np.zeros((self.size, self.dimension))  # 所有粒子的速度
       # self.p_best = np.zeros((self.size, self.dimension))  # 每个粒子最优的位置
        self.p_best = np.random.uniform(0.01, 0.9, (self.size, self.dimension))
       # self.g_best = np.zeros((1, self.dimension))[0]  # 全局最优的位置
        self.g_best = np.random.uniform(0.01, 0.9, self.dimension)
        self.p_best_fitness = np.zeros((self.size)) 
        self.g_best_fitness = 0
        self.best_eachslice=[]
        self.target_snr = target_snr  # 新增的目标SNR
        self.d = 3000  # 距离 (m)
        self.n0 = 10 ** (-114.45 / 10) * 1e-3  # 噪声密度转换为 W/Hz

        # 初始化第0代初始全局最优解
        for i in range(self.size): 
            for j in range(self.dimension):
                self.x[i][j] = random.uniform(self.bound[0][j], self.bound[1][j])#初始化每个粒子的位置 x1是0到0.6，x2是0.5到1
                self.v[i][j] = random.uniform(self.v_low, self.v_high) 
            self.p_best[i] = self.x[i] 
          
               
    def fitness(self, x): #优化函数
        """
        个体适应值计算
        """
        # snr_linear = 10 ** (self.target_snr / 10)
        # for i in range(2):  # 假设有2个切片
        #     p = x[i]
        #     b = x[i + 2]

        #     if b > 0:
        #         required_power = snr_linear * b * 1e6 * (self.d ** 2) * self.n0
        #         if required_power <= P_total / 2:  # 每个切片的最大功率限制
        #             x[i] = required_power
        #         else:
        #             x[i] = P_total / 2  # 如果所需功率超过单个切片的最大功率限制，则重新分配
        # 确保总功率和总带宽不超过限制
        total_power = sum(x[:2])
        total_bandwidth = sum(x[2:])

        if total_power > P_total:
            for i in range(2):
                x[i] = x[i] * P_total / total_power

        if total_bandwidth > B_total:
            for i in range(2):
                x[i + 2] = x[i + 2] * B_total / total_bandwidth
        
        sum_ssimilarity,each,results= main_compute_after(x)
        
        return sum_ssimilarity,each,results
 
    def update(self, size, c1, c2, w):
        for i in range(size):
            # 更新速度(核心公式) 公式：x(t+1) = w* x(t)+c1*r1*(pbest-x(t))+c2*r2*(gbest-x(t))   w:自身权重因子 c1,c2:学习因子  r1,r2:随机数
            self.v[i] = w * self.v[i] + c1 * random.uniform(0, 1) * (
                    self.p_best[i] - self.x[i]) + c2 * random.uniform(0, 1) * (self.g_best - self.x[i])
            # 速度限制
            for j in range(self.dimension):
                if self.v[i][j] < self.v_low:
                    self.v[i][j] = self.v_low
                if self.v[i][j] > self.v_high:
                    self.v[i][j] = self.v_high
            # 更新位置
            self.x[i] = self.x[i] + self.v[i]
            # 位置限制
            for j in range(self.dimension):
                if self.x[i][j] < self.bound[0][j]:
                    self.x[i][j] = self.bound[0][j]
                if self.x[i][j] > self.bound[1][j]:
                    self.x[i][j] = self.bound[1][j]

            # 计算当前粒子的适应度 更新p_best和g_best
            current_fitness,each_slice,ep_results = self.fitness(self.x[i])
            # 记录当前迭代的结果
            data_results[(self.size*self.gen)+i] = ep_results
            

            # 更新个体最佳解
            if current_fitness > self.p_best_fitness[i]:
                self.p_best[i] = self.x[i]
                self.p_best_fitness[i] = current_fitness
                #self.best_eachslice=each_slice
            # 检查并更新全局最佳解
            if current_fitness > self.g_best_fitness:
                self.g_best = self.x[i]
                self.g_best_fitness = current_fitness
                self.best_eachslice = each_slice

    def pso_after(self):
        best = []
        X1 = []
        X2 = []
        
        self.final_best = np.array([0.1,0.1,0.1,0.1]) #初始化全局最优解

        with tqdm(total=self.size * self.time) as percent:
            for gen in range(self.time):
                self.gen = gen
                c1 = 1.5 + np.sin(math.pi/2*(1-(2*gen/self.time))) # 学习因子
                c2 = 1.5 + np.sin(math.pi/2*((2*gen/self.time)-1))
                w = 1.6 - 1.2*gen/self.time# 自身权重因子
                print('\n --------当前为第{}次迭代------'.format(gen))
                self.update(self.size, c1 ,c2, w)
                percent.update(self.size)
                # current_g_best_fitness = self.fitness(self.g_best)
                # if current_g_best_fitness > self.fitness(self.final_best):
                self.final_best = self.g_best.copy()
                print('\n')
                print('\n 第{}次迭代,当前最佳位置：{}'.format(gen,self.final_best))
                temp = self.g_best_fitness
                print('\n 第{}次迭代,当前的最佳适应度：{}'.format(gen,temp))
                print('\n 第{}次迭代,当前最佳的每个切片的适应度：{}'.format(gen,self.best_eachslice))
                print('\n --------第{}次迭代结束------\n'.format(gen))
                best.append(temp)
                X1.append(self.final_best[0])
                X2.append(self.final_best[1])
                
            
        
        print("\n ----------------所有迭代结束---------------------------")
        print('\n 最终的最佳分配：{}'.format(self.final_best))
        print('\n 最终的最佳ssimilarity：{}'.format(self.g_best_fitness))
        print('\n 最终最佳的每个切片的ssimilarity：{}'.format(self.best_eachslice))


        t = [i for i in range(self.time)]
        plt.figure()
        plt.grid(ls='--')
        plt.plot(t, best, color='red', marker='.', ms=10)
        plt.rcParams['axes.unicode_minus'] = False
        plt.margins(0)
        plt.xlabel(u"迭代次数")  # X轴标签
        plt.ylabel(u"最大值")  # Y轴标签
        plt.title(u"迭代过程")  # 标题
        fig1_path = os.path.join(log_dir, 'PSO_最大值.png')
        plt.savefig(fig1_path)

        plt.figure()
        plt.grid(axis='both')
        plt.plot(t, X1, color='red', marker='.', ms=10)
        plt.rcParams['axes.unicode_minus'] = False
        plt.margins(0)
        plt.xlabel(u"迭代次数")  # X轴标签
        plt.ylabel(u"X1")  # Y轴标签
        plt.title(u"X1识别曲线")  # 标题
        fig2_path = os.path.join(log_dir, 'PSO_x1识别曲线.png')
        plt.savefig(fig2_path)
 
        plt.figure()
        plt.grid(axis='both')
        plt.plot(t, X2, color='red', marker='.', ms=10)
        plt.rcParams['axes.unicode_minus'] = False
        plt.margins(0)
        plt.xlabel(u"迭代次数")  # X轴标签
        plt.ylabel(u"X2")  # Y轴标签
        plt.title(u"X2识别曲线")  # 标题
        fig3_path = os.path.join(log_dir, 'PSO_x2识别曲线.png')
        plt.savefig(fig3_path)


def fitness_emergency(x,target_snr,target_snr_bad): #优化函数
        """
        个体适应值计算
        """
        P_total = 1  # 总功率限制 (W)
        B_total = 2  # 总带宽限制 (MHz)
        snr_linear = 10 ** (target_snr / 10)
        snr_linear_bad = 10 ** (target_snr_bad / 10)
        for i in range(3):  # 假设有3个切片
            p = x[i]
            b = x[i + 3]

            if b > 0:
                required_power = snr_linear * b * 1e6 * (3000 ** 2) * 10 ** (-114.45 / 10) * 1e-3
                required_power_bad = snr_linear_bad * b * 1e6 * (3000 ** 2) * 10 ** (-114.45 / 10) * 1e-3
                if i ==0 or i == 2:  
                    if required_power <= P_total*(required_power/(2*required_power+required_power_bad)): #按比例 # 每个切片的最大功率限制
                        
                        x[i] = required_power
                    else:
                        x[i] = P_total *(required_power/(2*required_power+required_power_bad))  # 如果所需功率超过单个切片的最大功率限制，则重新分配
                elif i ==1:  # 对于紧急任务的切片
                    if required_power_bad <= P_total*(required_power_bad/(2*required_power+required_power_bad)): #按比例 # 每个切片的最大功率限制
                        x[i] = required_power_bad
                    else:
                        x[i] = P_total *(required_power_bad/(2*required_power+required_power_bad))
        
        # 确保总功率和总带宽不超过限制
        total_power = sum(x[:3])
        total_bandwidth = sum(x[3:])
        
        if total_power > P_total:
            for i in range(3):
                x[i] = x[i] * P_total / total_power

        if total_bandwidth > B_total:
            for i in range(3):
                x[i + 3] = x[i + 3] * B_total / total_bandwidth
        
        sum_ssimilarity,each,results= main_compute(x)


        return sum_ssimilarity,each,results
        
  



if __name__ == '__main__':
 

    time = 10
    size = 5
    dimension = 6
    v_low = -0.1
    v_high = 0.1
    low = [0.001 , 0.001 , 0.001 , 0.001 , 0.001 , 0.001]
    #low=[pmin1,pmin2,pmin3,wmin1,wmin2,wmin3]
    up = [0.999, 0.999, 0.999, 1.999, 1.999, 1.999]
    P_total=1 #w
    B_total=2 #MHZ
    target_SNR = 6 #dB

    # 数据记录，记得修改这里的任务数
    data_results = [[{} for _ in range(5)] for _ in range(time*size)]

    pso = PSO(dimension, time, size, low, up, v_low, v_high,target_SNR)
    pso.pso()

    # 指定存储目录和文件名
    results_dir = f"./Records/netslice/SS/new_simulation_0809/{script_name}_{start_time}/"
    if not os.path.exists(results_dir):
        os.makedirs(results_dir)  # 如果目录不存在，则创建它
    results_filename = os.path.join(results_dir, f"{script_name}_{start_time}.json")
    # 将数据写入JSON文件
    with open(results_filename, 'w', encoding='utf-8') as f:
        json.dump(data_results, f, ensure_ascii=False, indent=4)
    print(f"\n Data has been saved to {results_filename}")

    target_SNR_bad = -6 #dB
    # 进行紧急任务的PSO优化
    sum_ssimilarity_1,each_2,results_3 = fitness_emergency(pso.g_best, target_SNR, target_SNR_bad)

    print("紧急任务开始")
    time_after = 10
    size_after = 5
    dimension_after = 4
    # v_low = -0.1
    # v_high = 0.1
    low_after = [0.001 , 0.001  , 0.001 , 0.001]
    #low=[pmin1,pmin2,pmin3,wmin1,wmin2,wmin3]
    up_after = [0.999, 0.999, 1.999, 1.999]
    # P_total=1 #w
    # B_total=2 #MHZ
    #target_SNR = 6 #dB

    # 数据记录，记得修改这里的任务数
    data_results_after = [[{} for _ in range(5)] for _ in range(time_after*size_after)]

    pso_after = PSO_after(dimension_after, time_after, size_after, low_after, up_after, v_low, v_high,target_SNR)
    pso_after.pso_after()

    # 指定存储目录和文件名
    results_dir = f"./Records/netslice/SS/new_simulation_0809/{script_name}_{start_time}/"
    if not os.path.exists(results_dir):
        os.makedirs(results_dir)  # 如果目录不存在，则创建它
    results_filename = os.path.join(results_dir, f"{script_name}_{start_time}_emergency.json")
    # 将数据写入JSON文件
    with open(results_filename, 'w', encoding='utf-8') as f:
        json.dump(data_results, f, ensure_ascii=False, indent=4)
    print(f"\n Data has been saved to {results_filename}")

    print("紧急情况后，最后这几个结果是",sum_ssimilarity_1,each_2,results_3)






    #算一下P和B的值
    #写时延和相似度约束,在main_compute里面写,直接全局定义threshold
    #先写相似度约束，时延再说，算出来的值和阈值比较，大于阈值则保留，小于阈值则认为相似度为0，任务失败









