# # -*- coding: utf-8 -*-
# """
# Created on Mon Jun  1 09:47:54 2020

# @author: HQ Xie
# utils.py
# """
# import os 
# import math
# import torch
# import time
# import torch.nn as nn
# import numpy as np
# from w3lib.html import remove_tags
# from nltk.translate.bleu_score import sentence_bleu
# from models.mutual_info import sample_batch, mutual_information
# from time_delay import compute_resource
# device = torch.device("cuda:1" if torch.cuda.is_available() else "cpu")

# class BleuScore():
#     def __init__(self, w1, w2, w3, w4):
#         self.w1 = w1 # 1-gram weights
#         self.w2 = w2 # 2-grams weights
#         self.w3 = w3 # 3-grams weights
#         self.w4 = w4 # 4-grams weights
    
#     def compute_blue_score(self, real, predicted):
#         score = []
#         for (sent1, sent2) in zip(real, predicted):
#             sent1 = remove_tags(sent1).split()
#             sent2 = remove_tags(sent2).split()
#             score.append(sentence_bleu([sent1], sent2, 
#                           weights=(self.w1, self.w2, self.w3, self.w4)))
#         return score
            

# class LabelSmoothing(nn.Module):
#     "Implement label smoothing."
#     def __init__(self, size, padding_idx, smoothing=0.0):
#         super(LabelSmoothing, self).__init__()
#         self.criterion = nn.CrossEntropyLoss()
#         self.padding_idx = padding_idx
#         self.confidence = 1.0 - smoothing
#         self.smoothing = smoothing
#         self.size = size
#         self.true_dist = None
        
#     def forward(self, x, target):
#         assert x.size(1) == self.size
#         true_dist = x.data.clone()
#         # 将数组全部填充为某一个值
#         true_dist.fill_(self.smoothing / (self.size - 2)) 
#         # 按照index将input重新排列 
#         true_dist.scatter_(1, target.data.unsqueeze(1), self.confidence) 
#         # 第一行加入了<strat> 符号，不需要加入计算
#         true_dist[:, self.padding_idx] = 0 #
#         mask = torch.nonzero(target.data == self.padding_idx)
#         if mask.dim() > 0:
#             true_dist.index_fill_(0, mask.squeeze(), 0.0)
#         self.true_dist = true_dist
#         return self.criterion(x, true_dist)
#     #这个类实现了标签平滑（Label Smoothing）技术，用于在训练神经网络时对标签进行平滑处理，
#     # 以缓解模型过拟合问题并提高泛化能力。它是nn.Module的子类，因此可以像其他 PyTorch 模块一样被集成到神经网络模型中。


# class NoamOpt:
#     #NoamOpt类是一个优化器包装类，用于实现一种特定的学习率调整策略（Noam 学习率调度策略）以及可能的权重衰减策略。
#     # 它包装了一个基础的优化器（如随机梯度下降（SGD）、Adam 等），并在训练过程中根据设定的规则调整优化器的学习率和权重衰减系数。
#     "Optim wrapper that implements rate."
#     def __init__(self, model_size, factor, warmup, optimizer):
#         self.optimizer = optimizer
#         self._step = 0
#         self.warmup = warmup
#         self.factor = factor
#         self.model_size = model_size
#         self._rate = 0
#         self._weight_decay = 0
        
#     def step(self):
#         "Update parameters and rate"
#         self._step += 1
#         rate = self.rate()
#         weight_decay = self.weight_decay()
#         for p in self.optimizer.param_groups:
#             p['lr'] = rate
#             p['weight_decay'] = weight_decay
#         self._rate = rate
#         self._weight_decay = weight_decay
#         # update weights
#         self.optimizer.step()
        
#     def rate(self, step = None):
#         "Implement `lrate` above"
#         if step is None:
#             step = self._step
            
#         # if step <= 3000 :
#         #     lr = 1e-3
            
#         # if step > 3000 and step <=9000:
#         #     lr = 1e-4
             
#         # if step>9000:
#         #     lr = 1e-5
         
#         lr = self.factor * \
#             (self.model_size ** (-0.5) *
#             min(step ** (-0.5), step * self.warmup ** (-1.5)))
  
#         return lr
    

#         # return lr
    
#     def weight_decay(self, step = None):
#         "Implement `lrate` above"
#         if step is None:
#             step = self._step
            
#         if step <= 3000 :
#             weight_decay = 1e-3
            
#         if step > 3000 and step <=9000:
#             weight_decay = 0.0005
             
#         if step>9000:
#             weight_decay = 1e-4

#         weight_decay =   0
#         return weight_decay

            
# class SeqtoText:
#     def __init__(self, vocb_dictionary, end_idx):
#         self.reverse_word_map = dict(zip(vocb_dictionary.values(), vocb_dictionary.keys()))
#         #zip实现词汇字典的键和值反转
       
#         self.end_idx = end_idx
        
 
#     def sequence_to_text(self, list_of_indices):
#         # Looking up words in dictionary
#         words = []
#         for idx in list_of_indices:
#             if idx == self.end_idx:
#                 break
#             else:
#                 words.append(self.reverse_word_map.get(idx))
#         words = ' '.join(words)
#         return(words)
#     #SeqtoText类用于将序列（通常是由索引表示的序列，例如在自然语言处理中，单词被转换为索引后的序列）转换回文本形式。
#     # 它依赖于一个词汇字典（vocb_dictionary）来进行索引到单词的映射
  

# class Channels():

#     def AWGN(self, Tx_sig, n_var):
#         Rx_sig = Tx_sig + torch.normal(0, n_var, size=Tx_sig.shape).to(device)
#         return Rx_sig

#     def Rayleigh(self, Tx_sig, n_var):
#         shape = Tx_sig.shape
#         H_real = torch.normal(0, math.sqrt(1/2), size=[1]).to(device)
#         H_imag = torch.normal(0, math.sqrt(1/2), size=[1]).to(device)
#         H = torch.Tensor([[H_real, -H_imag], [H_imag, H_real]]).to(device)
#         Tx_sig = torch.matmul(Tx_sig.view(shape[0], -1, 2), H)
#         Rx_sig = self.AWGN(Tx_sig, n_var)
#         # Channel estimation
#         Rx_sig = torch.matmul(Rx_sig, torch.inverse(H)).view(shape)

#         return Rx_sig

#     def Rician(self, Tx_sig, n_var, K=1):
#         shape = Tx_sig.shape
#         mean = math.sqrt(K / (K + 1))
#         std = math.sqrt(1 / (K + 1))
#         H_real = torch.normal(mean, std, size=[1]).to(device)
#         H_imag = torch.normal(mean, std, size=[1]).to(device)
#         H = torch.Tensor([[H_real, -H_imag], [H_imag, H_real]]).to(device)
#         Tx_sig = torch.matmul(Tx_sig.view(shape[0], -1, 2), H)
#         Rx_sig = self.AWGN(Tx_sig, n_var)
#         # Channel estimation
#         Rx_sig = torch.matmul(Rx_sig, torch.inverse(H)).view(shape)

#         return Rx_sig

# def initNetParams(model):
#     '''Init net parameters.'''
#     for p in model.parameters():
#         if p.dim() > 1:
#             nn.init.xavier_uniform_(p)
#     return model
         
# def subsequent_mask(size):
#     "Mask out subsequent positions."
#     attn_shape = (1, size, size) #一个方阵
#     # 产生下三角矩阵
#     subsequent_mask = np.triu(np.ones(attn_shape), k=1).astype('uint8')
#     #np.triu(...)函数用于获取上三角矩阵。
#     # 它接受全 1 数组作为输入，并通过k=1参数指定对角线偏移量为 1。这意味着主对角线及其以下的元素将被设置为 0，而主对角线以上（不包括主对角线）的元素保持为 1。
#     # 这样就创建了一个掩码矩阵，其中上三角部分（不包括对角线）为 1，表示需要屏蔽的位置，下三角部分（包括对角线）为 0，表示可以关注的位置
#     return torch.from_numpy(subsequent_mask)
# #这个函数用于创建一个掩码（mask），该掩码用于在序列处理（如注意力机制）中屏蔽掉当前位置之后的位置。
# # 这在某些情况下是很有用的，例如在生成文本时，不希望模型在生成当前单词时 “看到” 未来的单词，以模拟实际的生成过程
    
# def create_masks(src, trg, padding_idx):

#     src_mask = (src == padding_idx).unsqueeze(-2).type(torch.FloatTensor) #[batch, 1, seq_len]
#     #src==paddong_idx True表示是填充位置
#     trg_mask = (trg == padding_idx).unsqueeze(-2).type(torch.FloatTensor) #[batch, 1, seq_len]
#     look_ahead_mask = subsequent_mask(trg.size(-1)).type_as(trg_mask.data)
#     combined_mask = torch.max(trg_mask, look_ahead_mask)
#     #这样得到的combined_mask在填充位置和当前位置之后的位置都为1.0，其他位置为0.0，用于在计算中同时屏蔽目标数据中的填充位置和未来位置
#     return src_mask.to(device), combined_mask.to(device)

# def loss_function(x, trg, padding_idx, criterion):
    
#     loss = criterion(x, trg)
#     mask = (trg != padding_idx).type_as(loss.data)
#     # a = mask.cpu().numpy()
#     loss *= mask
    
#     return loss.mean()

# def PowerNormalize(x):
    
#     x_square = torch.mul(x, x)
#     power = torch.mean(x_square).sqrt()
#     if power > 1:
#         x = torch.div(x, power)
    
#     return x


# def SNR_to_noise(snr):
#     snr = 10 ** (snr / 10)
#     noise_std = 1 / np.sqrt(2 * snr)
#     #参数是分贝

#     return noise_std

# def train_step(model, src, trg, n_var, pad, opt, criterion, channel, mi_net=None):
#     model.train()

#     trg_inp = trg[:, :-1]
#     trg_real = trg[:, 1:]

#     channels = Channels()
#     opt.zero_grad()

#     with torch.autograd.profiler.profile(enabled=True, use_cuda=True, record_shapes=False, profile_memory=True, use_kineto=True) as prof:
 
#         src_mask, look_ahead_mask = create_masks(src, trg_inp, pad)
#         enc_output = model.encoder(src, src_mask)
#         channel_enc_output = model.channel_encoder(enc_output)
#         Tx_sig = PowerNormalize(channel_enc_output)

#         if channel == 'AWGN':
#             Rx_sig = channels.AWGN(Tx_sig, n_var)
#         elif channel == 'Rayleigh':
#             Rx_sig = channels.Rayleigh(Tx_sig, n_var)
#         elif channel == 'Rician':
#             Rx_sig = channels.Rician(Tx_sig, n_var)
#         else:
#             raise ValueError("Please choose from AWGN, Rayleigh, and Rician")

#         channel_dec_output = model.channel_decoder(Rx_sig)
#         dec_output = model.decoder(trg_inp, channel_dec_output, look_ahead_mask, src_mask)
#         pred = model.dense(dec_output)

#     p.export_chrome_trace('profile.json')
#     print("*****",p.total_average().cuda_time_total)
#     #print(prof.table())

#     # pred = model(src, trg_inp, src_mask, look_ahead_mask, n_var)
#     ntokens = pred.size(-1)
    
#     #y_est = x +  torch.matmul(n, torch.inverse(H))
#     #loss1 = torch.mean(torch.pow((x_est - y_est.view(x_est.shape)), 2))

#     loss = loss_function(pred.contiguous().view(-1, ntokens), 
#                          trg_real.contiguous().view(-1), 
#                          pad, criterion)

#     if mi_net is not None:
#         mi_net.eval()
#         joint, marginal = sample_batch(Tx_sig, Rx_sig)
#         mi_lb, _, _ = mutual_information(joint, marginal, mi_net)
#         loss_mine = -mi_lb
#         loss = loss + 0.0009 * loss_mine #原文中的公式(14)
#     # loss = loss_function(pred, trg_real, pad)

#     loss.backward() #反向传播 训练梯度
#     opt.step() #opt.step()根据计算得到的梯度更新模型的参数，以最小化损失函数

#     return loss.item(),prof.total_average().cuda_time_total 



# def train_mi(model, mi_net, src, n_var, padding_idx, opt, channel):
#     mi_net.train()
#     opt.zero_grad()
#     channels = Channels()
#     src_mask = (src == padding_idx).unsqueeze(-2).type(torch.FloatTensor).to(device)  # [batch, 1, seq_len]
#     enc_output = model.encoder(src, src_mask)
#     channel_enc_output = model.channel_encoder(enc_output)
#     Tx_sig = PowerNormalize(channel_enc_output)

#     if channel == 'AWGN':
#         Rx_sig = channels.AWGN(Tx_sig, n_var)
#     elif channel == 'Rayleigh':
#         Rx_sig = channels.Rayleigh(Tx_sig, n_var)
#     elif channel == 'Rician':
#         Rx_sig = channels.Rician(Tx_sig, n_var)
#     else:
#         raise ValueError("Please choose from AWGN, Rayleigh, and Rician")

#     joint, marginal = sample_batch(Tx_sig, Rx_sig)
#     mi_lb, _, _ = mutual_information(joint, marginal, mi_net)
#     loss_mine = -mi_lb

#     loss_mine.backward()
#     torch.nn.utils.clip_grad_norm_(mi_net.parameters(), 10.0)
#     opt.step()

#     return loss_mine.item()

# def val_step(model, src, trg, n_var, pad, criterion, channel):
#     #一个前向传播过程，计算模型损失值
#     # n_var:生成噪声的高斯分布的方差
#     # criterion：损失函数对象，用于计算模型输出与目标之间的差异
#     channels = Channels()
#     trg_inp = trg[:, :-1] #第二个批次，切掉最后一个元素 inp是input的意思
#     # 目的是获取解码器的输入。解码器在每个时间步尝试预测目标序列中的下一个元素。
#     # 因此，通过取目标序列去掉最后一个元素作为输入，
#     # 这样在训练过程中，解码器可以在每个时间步看到当前位置及之前的元素，并尝试预测下一个元素。
#     trg_real = trg[:, 1:]  # 第二个批次，切掉第一个元素
#     #这是为了获取真实的目标值，用于与解码器的输出进行比较计算损失。
#     # 由于解码器在预测时是基于当前及之前的输入来预测下一个元素，
#     # 所以真实的目标序列需要从第二个元素开始，与解码器的输出一一对应
#     src_mask, look_ahead_mask = create_masks(src, trg_inp, pad)
#     # 调用create_masks函数创建源序列掩码和前瞻掩码。
#     # 掩码在注意力机制中用于屏蔽某些位置，例如填充位置或未来的位置，以确保模型在计算注意力时只关注有效的信息。
#     enc_output = model.encoder(src, src_mask)
#     #将源序列和源序列掩码输入模型的编码器，得到编码器的输出。编码器通常用于提取源序列的特征表示。
#     channel_enc_output = model.channel_encoder(enc_output)
#     #将编码器的输出进一步通过一个特定的信道编码器进行处理，可能是为了适应不同的通信信道环境。
#     Tx_sig = PowerNormalize(channel_enc_output)
#     #对信道编码器的输出进行功率归一化操作，得到发送信号Tx_sig。

#     if channel == 'AWGN':
#         Rx_sig = channels.AWGN(Tx_sig, n_var)
#     elif channel == 'Rayleigh':
#         Rx_sig = channels.Rayleigh(Tx_sig, n_var)
#     elif channel == 'Rician':
#         Rx_sig = channels.Rician(Tx_sig, n_var)
#     else:
#         raise ValueError("Please choose from AWGN, Rayleigh, and Rician")

#     channel_dec_output = model.channel_decoder(Rx_sig)
#     dec_output = model.decoder(trg_inp, channel_dec_output, look_ahead_mask, src_mask)
#     pred = model.dense(dec_output) #self.dense = nn.Linear(d_model, trg_vocab_size)
#     #解码器的输出通过一个全连接层（可能是线性层）进行处理，得到模型的预测结果

#     # pred = model(src, trg_inp, src_mask, look_ahead_mask, n_var)
#     ntokens = pred.size(-1) #获取预测结果的最后一个维度大小，通常表示词汇表的大小
#     loss = loss_function(pred.contiguous().view(-1, ntokens), 
#                          trg_real.contiguous().view(-1), #转换为一维张量
#                          pad, criterion)
#     # loss = loss_function(pred, trg_real, pad)
    
#     return loss.item()
    
# def greedy_decode(model, src, n_var, max_len, padding_idx, start_symbol, channel):
#     """ 
#     这里采用贪婪解码器，如果需要更好的性能情况下，可以使用beam search decode
#     """
#     # create src_mask
#     channels = Channels()
#     src_mask = (src == padding_idx).unsqueeze(-2).type(torch.FloatTensor).to(device) #[batch, 1, seq_len]

#     enc_output = model.encoder(src, src_mask)
#     channel_enc_output = model.channel_encoder(enc_output)
#     Tx_sig = PowerNormalize(channel_enc_output)

#     if channel == 'AWGN':
#         Rx_sig = channels.AWGN(Tx_sig, n_var)
#     elif channel == 'Rayleigh':
#         Rx_sig = channels.Rayleigh(Tx_sig, n_var)
#     elif channel == 'Rician':
#         Rx_sig = channels.Rician(Tx_sig, n_var)
#     else:
#         raise ValueError("Please choose from AWGN, Rayleigh, and Rician")
            
#     #channel_enc_output = model.blind_csi(channel_enc_output)
          
#     memory = model.channel_decoder(Rx_sig)
    
#     outputs = torch.ones(src.size(0), 1).fill_(start_symbol).type_as(src.data)

#     for i in range(max_len - 1):
#         # create the decode mask
#         trg_mask = (outputs == padding_idx).unsqueeze(-2).type(torch.FloatTensor) #[batch, 1, seq_len]
#         look_ahead_mask = subsequent_mask(outputs.size(1)).type(torch.FloatTensor)
# #        print(look_ahead_mask)
#         combined_mask = torch.max(trg_mask, look_ahead_mask)
#         combined_mask = combined_mask.to(device)

#         # decode the received signal
#         dec_output = model.decoder(outputs, memory, combined_mask, None)
#         pred = model.dense(dec_output)
        
#         # predict the word
#         prob = pred[: ,-1:, :]  # (batch_size, 1, vocab_size)
#         #prob = prob.squeeze()

#         # return the max-prob index
#         _, next_word = torch.max(prob, dim = -1)
#         #next_word = next_word.unsqueeze(1)
        
#         #next_word = next_word.data[0]
#         outputs = torch.cat([outputs, next_word], dim=1)

#     return outputs



# -*- coding: utf-8 -*-
"""
Created on Mon Jun  1 09:47:54 2020

@author: HQ Xie
utils.py
"""
import os 
import math
import torch
import time
import torch.nn as nn
import numpy as np
from w3lib.html import remove_tags
from nltk.translate.bleu_score import sentence_bleu,SmoothingFunction
from models.mutual_info import sample_batch, mutual_information

device = torch.device("cuda:1" if torch.cuda.is_available() else "cpu")

class BleuScore():
    def __init__(self, w1, w2, w3, w4):
        self.w1 = w1 # 1-gram weights
        self.w2 = w2 # 2-grams weights
        self.w3 = w3 # 3-grams weights
        self.w4 = w4 # 4-grams weights
    
    def compute_blue_score(self, real, predicted):
        score = []
        for (sent1, sent2) in zip(real, predicted):
            sent1 = remove_tags(sent1).split()
            sent2 = remove_tags(sent2).split()
            score.append(sentence_bleu([sent1], sent2,
                          weights=(self.w1, self.w2, self.w3, self.w4)))
        return score
            

class LabelSmoothing(nn.Module):
    "Implement label smoothing."
    def __init__(self, size, padding_idx, smoothing=0.0):
        super(LabelSmoothing, self).__init__()
        self.criterion = nn.CrossEntropyLoss()
        self.padding_idx = padding_idx
        self.confidence = 1.0 - smoothing
        self.smoothing = smoothing
        self.size = size
        self.true_dist = None
        
    def forward(self, x, target):
        assert x.size(1) == self.size
        true_dist = x.data.clone()
        # 将数组全部填充为某一个值
        true_dist.fill_(self.smoothing / (self.size - 2)) 
        # 按照index将input重新排列 
        true_dist.scatter_(1, target.data.unsqueeze(1), self.confidence) 
        # 第一行加入了<strat> 符号，不需要加入计算
        true_dist[:, self.padding_idx] = 0 #
        mask = torch.nonzero(target.data == self.padding_idx)
        if mask.dim() > 0:
            true_dist.index_fill_(0, mask.squeeze(), 0.0)
        self.true_dist = true_dist
        return self.criterion(x, true_dist)
    #这个类实现了标签平滑（Label Smoothing）技术，用于在训练神经网络时对标签进行平滑处理，
    # 以缓解模型过拟合问题并提高泛化能力。它是nn.Module的子类，因此可以像其他 PyTorch 模块一样被集成到神经网络模型中。


class NoamOpt:
    #NoamOpt类是一个优化器包装类，用于实现一种特定的学习率调整策略（Noam 学习率调度策略）以及可能的权重衰减策略。
    # 它包装了一个基础的优化器（如随机梯度下降（SGD）、Adam 等），并在训练过程中根据设定的规则调整优化器的学习率和权重衰减系数。
    "Optim wrapper that implements rate."
    def __init__(self, model_size, factor, warmup, optimizer):
        self.optimizer = optimizer
        self._step = 0
        self.warmup = warmup
        self.factor = factor
        self.model_size = model_size
        self._rate = 0
        self._weight_decay = 0
        
    def step(self):
        "Update parameters and rate"
        self._step += 1
        rate = self.rate()
        weight_decay = self.weight_decay()
        for p in self.optimizer.param_groups:
            p['lr'] = rate
            p['weight_decay'] = weight_decay
        self._rate = rate
        self._weight_decay = weight_decay
        # update weights
        self.optimizer.step()
        
    def rate(self, step = None):
        "Implement `lrate` above"
        if step is None:
            step = self._step
            
        # if step <= 3000 :
        #     lr = 1e-3
            
        # if step > 3000 and step <=9000:
        #     lr = 1e-4
             
        # if step>9000:
        #     lr = 1e-5
         
        lr = self.factor * \
            (self.model_size ** (-0.5) *
            min(step ** (-0.5), step * self.warmup ** (-1.5)))
  
        return lr
    

        # return lr
    
    def weight_decay(self, step = None):
        "Implement `lrate` above"
        if step is None:
            step = self._step
            
        if step <= 3000 :
            weight_decay = 1e-3
            
        if step > 3000 and step <=9000:
            weight_decay = 0.0005
             
        if step>9000:
            weight_decay = 1e-4

        weight_decay =   0
        return weight_decay

            
class SeqtoText:
    def __init__(self, vocb_dictionary, end_idx):
        self.reverse_word_map = dict(zip(vocb_dictionary.values(), vocb_dictionary.keys()))
        #vocb_dictionary={"hello":1,"world":2,"wild":3}
        #zip实现词汇字典的键和值反转
        self.end_idx = end_idx
        
    def sequence_to_text(self, list_of_indices):
        # Looking up words in dictionary
        words = []
        for idx in list_of_indices:
            if idx == self.end_idx:
                break
            else:
                words.append(self.reverse_word_map.get(idx))
        words = ' '.join(words)
        return(words)
    #SeqtoText类用于将序列（通常是由索引表示的序列，例如在自然语言处理中，单词被转换为索引后的序列）转换回文本形式。
    # 它依赖于一个词汇字典（vocb_dictionary）来进行索引到单词的映射


class Channels():

    def AWGN(self, Tx_sig, n_var):
        Rx_sig = Tx_sig + torch.normal(0, n_var, size=Tx_sig.shape).to(device)
        return Rx_sig

    def Rayleigh(self, Tx_sig, n_var):
        shape = Tx_sig.shape
        H_real = torch.normal(0, math.sqrt(1/2), size=[1]).to(device)
        H_imag = torch.normal(0, math.sqrt(1/2), size=[1]).to(device)
        H = torch.Tensor([[H_real, -H_imag], [H_imag, H_real]]).to(device)
        Tx_sig = torch.matmul(Tx_sig.view(shape[0], -1, 2), H)
        Rx_sig = self.AWGN(Tx_sig, n_var)
        # Channel estimation
        Rx_sig = torch.matmul(Rx_sig, torch.inverse(H)).view(shape)

        return Rx_sig

    def Rician(self, Tx_sig, n_var, K=1):
        shape = Tx_sig.shape
        mean = math.sqrt(K / (K + 1))
        std = math.sqrt(1 / (K + 1))
        H_real = torch.normal(mean, std, size=[1]).to(device)
        H_imag = torch.normal(mean, std, size=[1]).to(device)
        H = torch.Tensor([[H_real, -H_imag], [H_imag, H_real]]).to(device)
        Tx_sig = torch.matmul(Tx_sig.view(shape[0], -1, 2), H)
        Rx_sig = self.AWGN(Tx_sig, n_var)
        # Channel estimation
        Rx_sig = torch.matmul(Rx_sig, torch.inverse(H)).view(shape)

        return Rx_sig

def initNetParams(model):
    '''Init net parameters.'''
    for p in model.parameters():
        if p.dim() > 1:
            nn.init.xavier_uniform_(p)
    return model
         
def subsequent_mask(size):
    "Mask out subsequent positions."
    attn_shape = (1, size, size) #一个方阵
    # 产生下三角矩阵
    subsequent_mask = np.triu(np.ones(attn_shape), k=1).astype('uint8')
    #np.triu(...)函数用于获取上三角矩阵。
    # 它接受全 1 数组作为输入，并通过k=1参数指定对角线偏移量为 1。这意味着主对角线及其以下的元素将被设置为 0，而主对角线以上（不包括主对角线）的元素保持为 1。
    # 这样就创建了一个掩码矩阵，其中上三角部分（不包括对角线）为 1，表示需要屏蔽的位置，下三角部分（包括对角线）为 0，表示可以关注的位置
    return torch.from_numpy(subsequent_mask)
#这个函数用于创建一个掩码（mask），该掩码用于在序列处理（如注意力机制）中屏蔽掉当前位置之后的位置。
# 这在某些情况下是很有用的，例如在生成文本时，不希望模型在生成当前单词时 “看到” 未来的单词，以模拟实际的生成过程
    
def create_masks(src, trg, padding_idx):

    src_mask = (src == padding_idx).unsqueeze(-2).type(torch.FloatTensor) #[batch, 1, seq_len]
    #src==paddong_idx True表示是填充位置
    trg_mask = (trg == padding_idx).unsqueeze(-2).type(torch.FloatTensor) #[batch, 1, seq_len]
    look_ahead_mask = subsequent_mask(trg.size(-1)).type_as(trg_mask.data)
    combined_mask = torch.max(trg_mask, look_ahead_mask)
    #这样得到的combined_mask在填充位置和当前位置之后的位置都为1.0，其他位置为0.0，用于在计算中同时屏蔽目标数据中的填充位置和未来位置
    return src_mask.to(device), combined_mask.to(device)

def loss_function(x, trg, padding_idx, criterion):
    
    loss = criterion(x, trg)
    mask = (trg != padding_idx).type_as(loss.data)
    # a = mask.cpu().numpy()
    loss *= mask
    
    return loss.mean()

def PowerNormalize(x):
    
    x_square = torch.mul(x, x)
    power = torch.mean(x_square).sqrt()
    if power > 1:
        x = torch.div(x, power)
    
    return x


def SNR_to_noise(snr):
    snr = 10 ** (snr / 10)
    noise_std = 1 / np.sqrt(2 * snr)
    #参数是分贝

    return noise_std

def train_step(model, src, trg, n_var, pad, opt, criterion, channel, mi_net=None):
    model.train()

    trg_inp = trg[:, :-1]
    trg_real = trg[:, 1:]

    channels = Channels()
    opt.zero_grad()
    
    src_mask, look_ahead_mask = create_masks(src, trg_inp, pad)
    
    enc_output = model.encoder(src, src_mask)
    channel_enc_output = model.channel_encoder(enc_output)
    Tx_sig = PowerNormalize(channel_enc_output)

    if channel == 'AWGN':
        Rx_sig = channels.AWGN(Tx_sig, n_var)
    elif channel == 'Rayleigh':
        Rx_sig = channels.Rayleigh(Tx_sig, n_var)
    elif channel == 'Rician':
        Rx_sig = channels.Rician(Tx_sig, n_var)
    else:
        raise ValueError("Please choose from AWGN, Rayleigh, and Rician")

    channel_dec_output = model.channel_decoder(Rx_sig)
    dec_output = model.decoder(trg_inp, channel_dec_output, look_ahead_mask, src_mask)
    pred = model.dense(dec_output)
    
    # pred = model(src, trg_inp, src_mask, look_ahead_mask, n_var)
    ntokens = pred.size(-1)
    
    #y_est = x +  torch.matmul(n, torch.inverse(H))
    #loss1 = torch.mean(torch.pow((x_est - y_est.view(x_est.shape)), 2))

    loss = loss_function(pred.contiguous().view(-1, ntokens), 
                         trg_real.contiguous().view(-1), 
                         pad, criterion)

    if mi_net is not None:
        mi_net.eval()
        joint, marginal = sample_batch(Tx_sig, Rx_sig)
        mi_lb, _, _ = mutual_information(joint, marginal, mi_net)
        loss_mine = -mi_lb
        loss = loss + 0.0009 * loss_mine #原文中的公式(14)
    # loss = loss_function(pred, trg_real, pad)

    loss.backward() #反向传播 训练梯度
    opt.step() #opt.step()根据计算得到的梯度更新模型的参数，以最小化损失函数

    return loss.item()


def train_mi(model, mi_net, src, n_var, padding_idx, opt, channel):
    mi_net.train()
    opt.zero_grad()
    channels = Channels()
    src_mask = (src == padding_idx).unsqueeze(-2).type(torch.FloatTensor).to(device)  # [batch, 1, seq_len]
    enc_output = model.encoder(src, src_mask)
    channel_enc_output = model.channel_encoder(enc_output)
    Tx_sig = PowerNormalize(channel_enc_output)

    if channel == 'AWGN':
        Rx_sig = channels.AWGN(Tx_sig, n_var)
    elif channel == 'Rayleigh':
        Rx_sig = channels.Rayleigh(Tx_sig, n_var)
    elif channel == 'Rician':
        Rx_sig = channels.Rician(Tx_sig, n_var)
    else:
        raise ValueError("Please choose from AWGN, Rayleigh, and Rician")

    joint, marginal = sample_batch(Tx_sig, Rx_sig)
    mi_lb, _, _ = mutual_information(joint, marginal, mi_net)
    loss_mine = -mi_lb

    loss_mine.backward()
    torch.nn.utils.clip_grad_norm_(mi_net.parameters(), 10.0)
    opt.step()

    return loss_mine.item()

def val_step(model, src, trg, n_var, pad, criterion, channel):
    #一个前向传播过程，计算模型损失值
    # n_var:生成噪声的高斯分布的方差
    # criterion：损失函数对象，用于计算模型输出与目标之间的差异
    channels = Channels()
    trg_inp = trg[:, :-1] #第二个批次，切掉最后一个元素 inp是input的意思
    # 目的是获取解码器的输入。解码器在每个时间步尝试预测目标序列中的下一个元素。
    # 因此，通过取目标序列去掉最后一个元素作为输入，
    # 这样在训练过程中，解码器可以在每个时间步看到当前位置及之前的元素，并尝试预测下一个元素。
    trg_real = trg[:, 1:]  # 第二个批次，切掉第一个元素
    #这是为了获取真实的目标值，用于与解码器的输出进行比较计算损失。
    # 由于解码器在预测时是基于当前及之前的输入来预测下一个元素，
    # 所以真实的目标序列需要从第二个元素开始，与解码器的输出一一对应
    src_mask, look_ahead_mask = create_masks(src, trg_inp, pad)
    # 调用create_masks函数创建源序列掩码和前瞻掩码。
    # 掩码在注意力机制中用于屏蔽某些位置，例如填充位置或未来的位置，以确保模型在计算注意力时只关注有效的信息。
    enc_output = model.encoder(src, src_mask)
    #将源序列和源序列掩码输入模型的编码器，得到编码器的输出。编码器通常用于提取源序列的特征表示。
    channel_enc_output = model.channel_encoder(enc_output)
    #将编码器的输出进一步通过一个特定的信道编码器进行处理，可能是为了适应不同的通信信道环境。
    Tx_sig = PowerNormalize(channel_enc_output)
    #对信道编码器的输出进行功率归一化操作，得到发送信号Tx_sig。

    if channel == 'AWGN':
        Rx_sig = channels.AWGN(Tx_sig, n_var)
    elif channel == 'Rayleigh':
        Rx_sig = channels.Rayleigh(Tx_sig, n_var)
    elif channel == 'Rician':
        Rx_sig = channels.Rician(Tx_sig, n_var)
    else:
        raise ValueError("Please choose from AWGN, Rayleigh, and Rician")

    channel_dec_output = model.channel_decoder(Rx_sig)
    dec_output = model.decoder(trg_inp, channel_dec_output, look_ahead_mask, src_mask)
    pred = model.dense(dec_output) #self.dense = nn.Linear(d_model, trg_vocab_size)
    #解码器的输出通过一个全连接层（可能是线性层）进行处理，得到模型的预测结果

    # pred = model(src, trg_inp, src_mask, look_ahead_mask, n_var)
    ntokens = pred.size(-1) #获取预测结果的最后一个维度大小，通常表示词汇表的大小
    loss = loss_function(pred.contiguous().view(-1, ntokens), 
                         trg_real.contiguous().view(-1), #转换为一维张量
                         pad, criterion)
    # loss = loss_function(pred, trg_real, pad)
    
    return loss.item()
    
def greedy_decode(model, src, n_var, max_len, padding_idx, start_symbol, channel):
    """ 
    这里采用贪婪解码器，如果需要更好的性能情况下，可以使用beam search decode
    out = greedy_decode(net, sents, noise_std, args.MAX_LENGTH, pad_idx,
                                        start_idx, args.channel)
    """
    encoder_delay=0
    # create src_mask
    channels = Channels()
    src_mask = (src == padding_idx).unsqueeze(-2).type(torch.FloatTensor).to(device) #[batch, 1, seq_len]

    # # 计算encoder的处理时间
    # encoder_start_event = torch.cuda.Event(enable_timing=True)
    # encoder_end_event = torch.cuda.Event(enable_timing=True)
    # encoder_start_event.record()

    enc_output = model.encoder(src, src_mask)

#     encoder_end_event.record()
#     torch.cuda.synchronize()
#    # encoder_elapsed_time_ms = encoder_start_event.elapsed_time(encoder_end_event)
#     encoder_delay = encoder_start_event.elapsed_time(encoder_end_event)
#     #print(f"Encoder处理时间：{encoder_delay} 毫秒")
  


    channel_enc_output = model.channel_encoder(enc_output)
    Tx_sig = PowerNormalize(channel_enc_output)

    if channel == 'AWGN':
        Rx_sig = channels.AWGN(Tx_sig, n_var)
    elif channel == 'Rayleigh':
        Rx_sig = channels.Rayleigh(Tx_sig, n_var)
    elif channel == 'Rician':
        Rx_sig = channels.Rician(Tx_sig, n_var)
    else:
        raise ValueError("Please choose from AWGN, Rayleigh, and Rician")
            
    #channel_enc_output = model.blind_csi(channel_enc_output)
          
    memory = model.channel_decoder(Rx_sig)
    
    outputs = torch.ones(src.size(0), 1).fill_(start_symbol).type_as(src.data)
    # decoder_delay=0
    for i in range(max_len - 1):
      
    
        # create the decode mask
        trg_mask = (outputs == padding_idx).unsqueeze(-2).type(torch.FloatTensor) #[batch, 1, seq_len]
        look_ahead_mask = subsequent_mask(outputs.size(1)).type(torch.FloatTensor)
#        print(look_ahead_mask)
        combined_mask = torch.max(trg_mask, look_ahead_mask)
        combined_mask = combined_mask.to(device)


        # decoder_start_event = torch.cuda.Event(enable_timing=True)
        # decoder_end_event = torch.cuda.Event(enable_timing=True)
        # decoder_start_event.record()

        # decode the received signal
        dec_output = model.decoder(outputs, memory, combined_mask, None)

        # decoder_end_event.record()
        # torch.cuda.synchronize()
        # decoder_elapsed_time_ms = decoder_start_event.elapsed_time(decoder_end_event)
        # decoder_delay += decoder_elapsed_time_ms
      
        

        pred = model.dense(dec_output)
        
        # predict the word
        prob = pred[: ,-1:, :]  # (batch_size, 1, vocab_size)
        #prob = prob.squeeze()

        # return the max-prob index
        _, next_word = torch.max(prob, dim = -1)
        #next_word = next_word.unsqueeze(1)
        
        #next_word = next_word.data[0]
        outputs = torch.cat([outputs, next_word], dim=1)
    # #print(f"Decoder处理时间：{decoder_delay} 毫秒")
    # delay=encoder_delay+decoder_delay
    return outputs,_




