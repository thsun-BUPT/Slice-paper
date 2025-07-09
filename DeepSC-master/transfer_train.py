# -*- coding: utf-8 -*-
"""
Created on Tue May 26 16:59:14 2020

@author: HQ Xie
"""
import os
import argparse
import time
import json
import random
import torch
import torch.nn as nn
import numpy as np
from utils import SNR_to_noise, initNetParams, train_step, val_step, train_mi
from dataset import EurDataset, collate_data
from models.transceiver import DeepSC
from models.mutual_info import Mine
from torch.utils.data import DataLoader
from tqdm import tqdm
# from time_delay import compute_resource

parser = argparse.ArgumentParser()
#parser.add_argument('--data-dir', default='data/train_data.pkl', type=str) 

parser.add_argument('--vocab-file', default='europarl/vocab_en.json', type=str)
parser.add_argument('--checkpoint-path-load', default='checkpoints/1204/deepsc-AWGN-enorigin_layer5', type=str)
parser.add_argument('--checkpoint-path', default='checkpoints/1204/deepsc-AWGN-en70%_layer5', type=str)
parser.add_argument('--channel', default='AWGN', type=str, help = 'Please choose AWGN, Rayleigh, and Rician')
parser.add_argument('--MAX-LENGTH', default=30, type=int)
parser.add_argument('--MIN-LENGTH', default=4, type=int)
parser.add_argument('--d-model', default=128, type=int)
parser.add_argument('--dff', default=512, type=int)
parser.add_argument('--num-layers', default=5, type=int)
parser.add_argument('--num-heads', default=8, type=int)
parser.add_argument('--batch-size', default=128, type=int)
parser.add_argument('--epochs', default=80, type=int)   


device = torch.device("cuda:1" if torch.cuda.is_available() else "cpu")

def setup_seed(seed):
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    np.random.seed(seed)
    random.seed(seed)
    torch.backends.cudnn.deterministic = True
#定义了一个名为setup_seed的函数，其目的是设置各种随机数生成器的种子，以确保在程序运行过程中能够复现相同的随机结果。
# 这在深度学习等涉及随机初始化和随机操作的场景中非常重要，例如在模型训练时，为了保证每次运行代码得到相同的初始化参数和随机操作结果，便于调试和比较不同实验条件下的结果。


def validate(epoch, args, net):
    test_eur = EurDataset('test')
    test_iterator = DataLoader(test_eur, batch_size=args.batch_size, num_workers=0,
                                pin_memory=True, collate_fn=collate_data)
    #num_workers=0表示不使用多进程数据加载（可以根据实际情况调整以提高数据加载速度），
    # pin_memory=True将数据张量固定在内存中，这样可以加快数据传输到 GPU 的速度（如果使用 GPU 的话），
    # collate_fn=collate_data指定了一个用于整理批次数据的函数（可能用于对数据进行填充、转换等操作，以使其符合模型输入的要求）。
    net.eval() #神经网络进入评估模式
    pbar = tqdm(test_iterator) # 进度条
    total = 0
    with torch.no_grad():
        for sents in pbar:
            sents = sents.to(device)
            loss = val_step(net, sents, sents, 0.1, pad_idx,
                             criterion, args.channel)

            total += loss
            pbar.set_description(
                'Epoch: {}; Type: VAL; Loss: {:.5f}'.format(
                    epoch + 1, loss
                )
            )

    return total/len(test_iterator) #平均损失
#在测试集上评估给定的神经网络模型（net）的性能，计算并返回测试集上的平均损失



def train(epoch, args, net, mi_net=None):
    train_eur= EurDataset('train')
    train_iterator = DataLoader(train_eur, batch_size=args.batch_size, num_workers=0,
                                pin_memory=True, collate_fn=collate_data)
    pbar = tqdm(train_iterator)

    noise_std = np.random.uniform(SNR_to_noise(5), SNR_to_noise(10), size=(1))
    #生成一个随机的噪声标准差，范围在对应信噪比为 5 和 10 的噪声标准差之间。
    
    for sents in pbar:
       # print("data shape is:",sents.shape)
        sents = sents.to(device)
   
        if mi_net is not None:
            mi = train_mi(net, mi_net, sents, 0.1, pad_idx, mi_opt, args.channel)
            loss= train_step(net, sents, sents, 0.1, pad_idx,
                              optimizer, criterion, args.channel, mi_net)
            pbar.set_description(
                'Epoch: {};  Type: Train; Loss: {:.5f}; MI {:.5f}'.format(
                    epoch + 1, loss, mi
                )
            )
        else:
            loss= train_step(net, sents, sents, noise_std[0], pad_idx,
                              optimizer, criterion, args.channel)
            pbar.set_description(
                'Epoch: {};  Type: Train; Loss: {:.5f}'.format(
                    epoch + 1, loss
                )
            )
        # process_delay.append(pro_delay_eachsent)
    # avg_delay_eachepoch= sum(process_delay)/len(process_delay)


def load_and_freeze_model(args, device):
    checkpoint_path = os.path.join(args.checkpoint_path_load, 'checkpoint_{}.pth'.format(str(args.epochs).zfill(2)))
    deepsc = DeepSC(args.num_layers, len(vocab['token_to_idx']), len(vocab['token_to_idx']),
                    len(vocab['token_to_idx']), len(vocab['token_to_idx']), args.d_model, args.num_heads,
                    args.dff, 0.1).to(device)
    checkpoint = torch.load(checkpoint_path)
    deepsc.load_state_dict(checkpoint)

    # 假设DeepSC模型中的信道编码层是channel_encoder，信道解码层是channel_decoder
    # 这里需要根据实际模型结构进行调整
    for param in deepsc.channel_encoder.parameters():
        param.requires_grad = False
    for param in deepsc.channel_decoder.parameters():
        param.requires_grad = False

    return deepsc
    


def retrain(epoch, args, net, mi_net=None):
    train_eur = EurDataset('train')
    train_iterator = DataLoader(train_eur, batch_size=args.batch_size, num_workers=0,
                                pin_memory=True, collate_fn=collate_data)
    pbar = tqdm(train_iterator)

    noise_std = np.random.uniform(SNR_to_noise(5), SNR_to_noise(10), size=(1))

    for sents in pbar:
        sents = sents.to(device)

        if mi_net is not None:
            mi = train_mi(net, mi_net, sents, 0.1, pad_idx, mi_opt, args.channel)
            loss = train_step(net, sents, sents, 0.1, pad_idx,
                              optimizer, criterion, args.channel, mi_net)
            pbar.set_description(
                'Epoch: {};  Type: Train; Loss: {:.5f}; MI {:.5f}'.format(
                    epoch + 1, loss, mi
                )
            )
        else:
            loss = train_step(net, sents, sents, noise_std[0], pad_idx,
                              optimizer, criterion, args.channel)
            pbar.set_description(
                'Epoch: {};  Type: Train; Loss: {:.5f}'.format(
                    epoch + 1, loss
                )
            )



if __name__ == '__main__':
    # setup_seed(10)
    args = parser.parse_args()
    args.vocab_file = './' + args.vocab_file

    """ preparing the dataset """
    vocab = json.load(open(args.vocab_file, 'rb'))
    token_to_idx = vocab['token_to_idx']
    num_vocab = len(token_to_idx)
    pad_idx = token_to_idx["<PAD>"]
    start_idx = token_to_idx["<START>"]
    end_idx = token_to_idx["<END>"]


    """ define optimizer and loss function """
    # deepsc = DeepSC(args.num_layers, num_vocab, num_vocab,
    #                     num_vocab, num_vocab, args.d_model, args.num_heads,
    #                     args.dff, 0.1).to(device)
    deepsc = load_and_freeze_model(args,device)
    mi_net = Mine().to(device)
    criterion = nn.CrossEntropyLoss(reduction = 'none')
    optimizer = torch.optim.Adam(deepsc.parameters(),
                                 lr=1e-4, betas=(0.9, 0.98), eps=1e-8, weight_decay = 5e-4)
    mi_opt = torch.optim.Adam(mi_net.parameters(), lr=1e-3)
    #opt = NoamOpt(args.d_model, 1, 4000, optimizer)
    initNetParams(deepsc)
    avg_delay=[]
    for epoch in range(args.epochs):
        start = time.time()
        record_acc = 10

        train(epoch, args, deepsc)
        avg_acc = validate(epoch, args, deepsc)

        if avg_acc < record_acc:
            if not os.path.exists(args.checkpoint_path):
                os.makedirs(args.checkpoint_path)
            with open(args.checkpoint_path + '/checkpoint_{}.pth'.format(str(epoch + 1).zfill(2)), 'wb') as f:
                torch.save(deepsc.state_dict(), f)
            record_acc = avg_acc
    record_loss = []
    #print("en10模型参数迁移训练，冻结channel层参数,AWGN")
    print("en的数据集.70相似度AWGN训练")
    # total_avg_delay = sum(avg_delay)/len(avg_delay) 


        

