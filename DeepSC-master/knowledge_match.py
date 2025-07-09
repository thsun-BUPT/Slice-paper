import numpy as np
import torch
import torch.nn as nn
import torch.utils.data as Data
from sklearn.decomposition import PCA
# import torchvision
# import torchvision.models as models
#import matplotlib.pyplot as plt
#from torch.profiler import profile, record_function, ProfilerActivity,tensorboard_trace_handler
import os
import time
import math


device = torch.device("cuda:1" if torch.cuda.is_available() else "cpu")

class CKA(object):
    def __init__(self):
        pass

    def centering(self, K): #矩阵的中心化操作 K：输入矩阵，与其是一个二维数组
        n = K.shape[0] #获取行数
        unit = np.ones([n, n]) #n*n 全是1的方阵
        I = np.eye(n) #创建一个n*n的单位矩阵
        H = I - unit / n
        return np.dot(np.dot(H, K), H) #np.dot:矩阵乘法 这个结果是通过将原始矩阵减去其行均值和列均值得到的，使得矩阵的中心在原点附近

    def rbf(self, X, sigma=None): #这个函数实现了计算径向基函数（RBF）核矩阵。
        #sigma：RBF 核的参数，即高斯核的带宽
        GX = np.dot(X, X.T) #GX对称矩阵
        KX = np.diag(GX) - GX + (np.diag(GX) - GX).T #X中第i个样本和第j个样本之间的某种距离度量，欧氏距离 这一步将对角线元素从原矩阵中减掉
        #行与行之间的距离
        if sigma is None:
            mdist = np.median(KX[KX != 0]) #算距离的中位数  这里的距离只是一种关系
            sigma = math.sqrt(mdist)
        KX *= - 0.5 / (sigma * sigma)
        KX = np.exp(KX)
        return KX
#希尔伯特 - 施密特独立性准则 HSIC
    def kernel_HSIC(self, X, Y, sigma):
        return np.sum(self.centering(self.rbf(X, sigma)) * self.centering(self.rbf(Y, sigma))) #RBF+中心化操作 相乘再求和
     #HSIC 可以用于判断两个数据集之间的独立性或相关性。如果 HSIC 值接近 0，则说明两个数据集之间的相关性较弱；如果 HSIC 值较大，则说明两个数据集之间存在较强的相关性
    def linear_HSIC(self, X, Y):
        L_X = X @ X.T #@是矩阵乘法的意思 称为线性核矩阵
        L_Y = Y @ Y.T
        return np.sum(self.centering(L_X) * self.centering(L_Y))
     #线性 HSIC 可以用于分析两个数据集之间的线性关系。如果线性 HSIC 值接近 0，则说明两个数据集在线性变换下独立性较强；如果值较大，则说明存在较强的线性相关性。
    def linear_CKA(self, X, Y): #线性中心核对齐
        hsic = self.linear_HSIC(X, Y) #线性相关性
        var1 = np.sqrt(self.linear_HSIC(X, X))
        var2 = np.sqrt(self.linear_HSIC(Y, Y))
        #计算X，Y自身的线性 HSIC 值并取平方根，这可以看作是X，Y的某种 “范数”，衡量了X,Y内部的线性结构特征
        return hsic / (var1 * var2)

    def kernel_CKA(self, X, Y, sigma=None): #核函数来计算相似性，能够捕捉到数据之间的非线性关系
        hsic = self.kernel_HSIC(X, Y, sigma)
        var1 = np.sqrt(self.kernel_HSIC(X, X, sigma))
        var2 = np.sqrt(self.kernel_HSIC(Y, Y, sigma))

        return hsic / (var1 * var2)



class CudaCKA(object):
    def __init__(self, device):
        self.device = device

    def centering(self, K):
        n = K.shape[0]
        unit = torch.ones([n, n], device=self.device)
        I = torch.eye(n, device=self.device)
        H = I - unit / n
        return torch.matmul(torch.matmul(H, K), H)

    def rbf(self, X, sigma=None):
        GX = torch.matmul(X, X.T)
        KX = torch.diag(GX) - GX + (torch.diag(GX) - GX).T
        if sigma is None:
            mdist = torch.median(KX[KX != 0])
            sigma = math.sqrt(mdist)
        KX *= - 0.5 / (sigma * sigma)
        KX = torch.exp(KX)
        return KX

    def kernel_HSIC(self, X, Y, sigma):
        return torch.sum(self.centering(self.rbf(X, sigma)) * self.centering(self.rbf(Y, sigma)))

    def linear_HSIC(self, X, Y):
        L_X = torch.matmul(X, X.T)
        L_Y = torch.matmul(Y, Y.T)
        return torch.sum(self.centering(L_X) * self.centering(L_Y))

    def linear_CKA(self, X, Y):
        hsic = self.linear_HSIC(X, Y)
        var1 = torch.sqrt(self.linear_HSIC(X, X))
        var2 = torch.sqrt(self.linear_HSIC(Y, Y))

        return hsic / (var1 * var2)

    def kernel_CKA(self, X, Y, sigma=None):
        hsic = self.kernel_HSIC(X, Y, sigma)
        var1 = torch.sqrt(self.kernel_HSIC(X, X, sigma))
        var2 = torch.sqrt(self.kernel_HSIC(Y, Y, sigma))
        return hsic / (var1 * var2)


X_link="./checkpoints/1127/deepsc-Rayleigh-en1127_ori/checkpoint_30.pth"
Y_link="./checkpoints/1127/deepsc-Rayleigh-en1127_transfer/checkpoint_30.pth"
check_point_encoder1=torch.load(X_link,map_location=torch.device('cuda:1'))
weight_matrix_encoder1 = check_point_encoder1['encoder.embedding.weight']
#np_matrix1 = weight_matrix_encoder1.cpu().numpy()
check_point_encoder2=torch.load(Y_link,map_location=torch.device('cuda:1'))
weight_matrix_encoder2 = check_point_encoder2['encoder.embedding.weight']
#np_matrix2 = weight_matrix_encoder2.cpu().numpy()
print("第一个矩阵的形状",weight_matrix_encoder1.shape)
print("第二个矩阵的形状",weight_matrix_encoder2.shape)





cudacka=CudaCKA(device)
min_rows=min(weight_matrix_encoder1.shape[0],weight_matrix_encoder2.shape[0])
X_reshaped = weight_matrix_encoder1[:min_rows, :]
Y_reshaped = weight_matrix_encoder2[:min_rows, :]
#print('Linear CKA, between X and Y: {}'.format(cudacka.linear_CKA(weight_matrix_encoder1, weight_matrix_encoder2 )))

print('Linear CKA, between X and Y: {}'.format(cudacka.linear_CKA(X_reshaped, Y_reshaped )))

print('RBF Kernel CKA, between X and Y: {}'.format(cudacka.kernel_CKA(X_reshaped, Y_reshaped )))
#print('RBF Kernel CKA, between X and Y: {}'.format(cudacka.kernel_CKA(weight_matrix_encoder1, weight_matrix_encoder2 )))

print("ckeckpoint is: ",X_link,Y_link)





# check_point_encoder1=torch.load("./checkpoints/deepsc-Rayleigh-en_origin/checkpoint_01.pth")
# weight_matrix_encoder1 = check_point_encoder1['encoder.embedding.weight']
# #np_matrix1 = weight_matrix_encoder1.cpu().numpy()
# check_point_encoder2=torch.load("./checkpoints/deepsc-Rayleigh-en_20%mismatch/checkpoint_01.pth")
# weight_matrix_encoder2 = check_point_encoder2['encoder.embedding.weight']
# #np_matrix2 = weight_matrix_encoder2.cpu().numpy()
# print("第一个矩阵的形状",weight_matrix_encoder1.shape)
# print("第二个矩阵的形状",weight_matrix_encoder2.shape)


# def cosine_similarity_vector(a, b):
#     """
#     计算两个向量的余弦相似度
#     """
#     dot_product = np.dot(a, b)
#     norm_a = np.linalg.norm(a)
#     norm_b = np.linalg.norm(b)
#     similarity = dot_product / (norm_a * norm_b)
#     return similarity

# def cosine_similarity_matrix_rows(matrix_a, matrix_b):
#     """
#     通过将矩阵按行展开为向量，计算两个矩阵的余弦相似度
#     返回一个矩阵，其元素(i,j)表示matrix_a的第i行向量与matrix_b的第j行向量的余弦相似度
#     """
#     num_rows_a = matrix_a.shape[0]
#     num_rows_b = matrix_b.shape[0]
#     similarity_matrix = np.zeros((num_rows_a, num_rows_b))
#     for i in range(num_rows_a):
#         for j in range(num_rows_b):
#             row_vector_a = matrix_a[i]
#             row_vector_b = matrix_b[j]
#             similarity_matrix[i, j] = cosine_similarity_vector(row_vector_a, row_vector_b)
#     return similarity_matrix

# # 示例矩阵
# matrix_a = weight_matrix_encoder1.cpu().numpy()
# matrix_b = weight_matrix_encoder2.cpu().numpy()

# similarity_matrix_result = cosine_similarity_matrix_rows(matrix_a, matrix_b)
# print("按行展开计算两个矩阵的余弦相似度矩阵:\n", similarity_matrix_result)


# 皮尔逊相关系数
# import numpy as np


# def pearson_correlation_coefficient(vector1, vector2):


#     # 计算向量的均值
#     mean1 = np.mean(vector1)
#     mean2 = np.mean(vector2)

#     # 计算分子
#     numerator = np.sum((vector1 - mean1) * (vector2 - mean2))

#     # 计算分母
#     denominator = np.sqrt(np.sum((vector1 - mean1) ** 2) * np.sum((vector2 - mean2) ** 2))

#     # 处理分母为0的情况（避免除零错误）
#     if denominator == 0:
#         return 0

#     # 计算皮尔逊相关系数
#     correlation_coefficient = numerator / denominator
#     return correlation_coefficient


# def average_pearson_correlation(matrix1, matrix2):
#     num_rows = matrix1.shape[0]
#     total_correlation = 0

#     for i in range(num_rows):
#         row1 = matrix1[i]
#         row2 = matrix2[i]
#         correlation = pearson_correlation_coefficient(row1, row2)
#         total_correlation += correlation

#     average_correlation = total_correlation / num_rows
#     return average_correlation

# if __name__=="__main__":
#     average_pearson_correlation(weight_matrix_encoder1,weight_matrix_encoder2)