
# !usr/bin/env python
# -*- coding:utf-8 _*-
"""
@Author: Huiqiang Xie
@File: performance.py
@Time: 2021/4/1 11:48
"""
import os
import json
import torch
import argparse
import numpy as np
from dataset import EurDataset, collate_data
from models.transceiver import DeepSC
from torch.utils.data import DataLoader
from utils import BleuScore, SNR_to_noise, greedy_decode, SeqtoText
from tqdm import tqdm
from sklearn.preprocessing import normalize
# from tensorflow import keras
# from bert4keras.backend import keras
# from bert4keras.bert import build_bert_model # type: ignore
# from bert4keras.tokenizer import Tokenizer # type: ignore
# from w3lib.html import remove_tags

#用1202的70%别用1201的了

parser = argparse.ArgumentParser()
#parser.add_argument('--data-dir', default='europarl/train_data-en1127_transfer.pkl', type=str)
parser.add_argument('--vocab-file', default='europarl/vocab_en.json', type=str)
#parser.add_argument('--vocab-file', default='/mnt/nfs/thsun/PytorchCodes/DeepSC-master/europarl/vocab.json', type=str)
parser.add_argument('--checkpoint-path', default='checkpoints/1201/deepsc-AWGN-enorigin_layer3', type=str)
parser.add_argument('--channel', default='AWGN', type=str)
parser.add_argument('--MAX-LENGTH', default=20, type=int)
parser.add_argument('--MIN-LENGTH', default=4, type=int)
parser.add_argument('--d-model', default=128, type = int)
parser.add_argument('--dff', default=512, type=int)
parser.add_argument('--num-layers', default=3, type=int)
parser.add_argument('--num-heads', default=8, type=int)
parser.add_argument('--batch-size', default=64, type=int)
parser.add_argument('--epochs', default=1, type = int)
parser.add_argument('--bert-config-path', default='./cased_L-12_H-768_A-12/bert_config.json', type = str)
parser.add_argument('--bert-checkpoint-path', default='./cased_L-12_H-768_A-12/bert_model.ckpt', type = str)
parser.add_argument('--bert-dict-path', default='./cased_L-12_H-768_A-12/vocab.txt', type = str)

device = torch.device("cuda:1" if torch.cuda.is_available() else "cpu")


# using pre-trained model to compute the sentence similarity
# # class Similarity():
#     def __init__(self, config_path, checkpoint_path, dict_path):
#         self.model1 = build_bert_model(config_path, checkpoint_path, with_pool=True)
#         self.model = keras.Model(inputs=self.model1.input,
#                                  outputs=self.model1.get_layer('Encoder-11-FeedForward-Norm').output)
#         # build tokenizer
#         self.tokenizer = Tokenizer(dict_path, do_lower_case=True)
        
#         # 使用 BERT 类构建模型
#         # bert_model = BERT(
#         #     config_path=config_path,
#         #     checkpoint_path=checkpoint_path,
#         #     with_pool=True  # 设置为 True 时获取池化输出，适合分类任务
#         # )

#         # # 获取 Keras 模型
#         # self.model = bert_model.model

#         # # 初始化分词器
#         # self.tokenizer = Tokenizer(dict_path, do_lower_case=True)

#     def compute_similarity(self, real, predicted):
#         token_ids1, segment_ids1 = [], []
#         token_ids2, segment_ids2 = [], []
#         score = []

#         for (sent1, sent2) in zip(real, predicted):
#             sent1 = remove_tags(sent1)
#             sent2 = remove_tags(sent2)

#             ids1, sids1 = self.tokenizer.encode(sent1)
#             ids2, sids2 = self.tokenizer.encode(sent2)

#             token_ids1.append(ids1)
#             token_ids2.append(ids2)
#             segment_ids1.append(sids1)
#             segment_ids2.append(sids2)

#         token_ids1 = keras.preprocessing.sequence.pad_sequences(token_ids1, maxlen=32, padding='post')
#         token_ids2 = keras.preprocessing.sequence.pad_sequences(token_ids2, maxlen=32, padding='post')

#         segment_ids1 = keras.preprocessing.sequence.pad_sequences(segment_ids1, maxlen=32, padding='post')
#         segment_ids2 = keras.preprocessing.sequence.pad_sequences(segment_ids2, maxlen=32, padding='post')

#         vector1 = self.model.predict([token_ids1, segment_ids1])
#         vector2 = self.model.predict([token_ids2, segment_ids2])

#         vector1 = np.sum(vector1, axis=1)
#         vector2 = np.sum(vector2, axis=1)

#         vector1 = normalize(vector1, axis=0, norm='max')
#         vector2 = normalize(vector2, axis=0, norm='max')

#         dot = np.diag(np.matmul(vector1, vector2.T))  # a*b
#         a = np.diag(np.matmul(vector1, vector1.T))  # a*a
#         b = np.diag(np.matmul(vector2, vector2.T))

#         a = np.sqrt(a)
#         b = np.sqrt(b)

#         output = dot / (a * b)
#         score = output.tolist()

#         return score


def performance(args, SNR, net):
    #similarity = Similarity(args.bert_config_path, args.bert_checkpoint_path, args.bert_dict_path)
    # bleu_score_1gram = BleuScore(1, 0, 0, 0)
    bleu_score_1gram = BleuScore(0.25, 0.25, 0.25, 0.25)

    score = []
    score2 = []
    net.eval()
    with torch.no_grad():
        for epoch in range(args.epochs):
            Tx_word = []
            Rx_word = []

            for snr in tqdm(SNR):
                word = []
                target_word = []
                noise_std = SNR_to_noise(snr)

                for sents in test_iterator:

                    sents = sents.to(device)
                    # src = batch.src.transpose(0, 1)[:1]
                    target = sents

                    out,_ = greedy_decode(net, sents, noise_std, args.MAX_LENGTH, pad_idx,
                                        start_idx, args.channel)

                    sentences = out.cpu().numpy().tolist()
                    result_string = list(map(StoT.sequence_to_text, sentences))
                    word = word + result_string

                    target_sent = target.cpu().numpy().tolist()
                    result_string = list(map(StoT.sequence_to_text, target_sent))
                    target_word = target_word + result_string

                Tx_word.append(word)
                Rx_word.append(target_word)
            print("TX_word:",len(Tx_word))
            print("RX_word:",len(Rx_word))
           
            bleu_score = []
            sim_score = []
            for sent1, sent2 in zip(Tx_word, Rx_word):
                # 1-gram
                #bleu_score = []
                bleu_score.append(bleu_score_1gram.compute_blue_score(sent1, sent2)) # 7*num_sent
               # print("origin bleu",bleu_score)
                print("bleu_score:", np.mean(bleu_score))
                #sim_score.append(similarity.compute_similarity(sent1, sent2)) # 7*num_sent
              #  print("sim_score:", np.mean(sim_score))
            bleu_score = np.array(bleu_score)
            # print("bleu score array",bleu_score)
            # print(len(bleu_score))
            # #print(len(bleu_score[1]))
            bleu_score = np.mean(bleu_score, axis=1)
            # print("bleu score array mean",bleu_score)
            # print("bleu score array mean shape",bleu_score.shape)
            score.append(bleu_score)
            print("score:",score)

            # sim_score = np.array(sim_score)
            # sim_score = np.mean(sim_score, axis=1)
            # score2.append(sim_score)

    score1 = np.mean(np.array(score), axis=0)
    #score2 = np.mean(np.array(score2), axis=0)

    #return score1, score2
    return score1

if __name__ == '__main__':
    args = parser.parse_args()
    # SNR = [0,6,12]
    SNR=[6]
    args.vocab_file = './' + args.vocab_file
    vocab = json.load(open(args.vocab_file, 'rb'))
    token_to_idx = vocab['token_to_idx']
    idx_to_token = dict(zip(token_to_idx.values(), token_to_idx.keys()))
    num_vocab = len(token_to_idx)
    pad_idx = token_to_idx["<PAD>"]
    start_idx = token_to_idx["<START>"]
    end_idx = token_to_idx["<END>"]

    """ define optimizer and loss function """
    deepsc = DeepSC(args.num_layers, num_vocab, num_vocab,
                        num_vocab, num_vocab, args.d_model, args.num_heads,
                        args.dff, 0.1).to(device)

    model_paths = []
    for fn in os.listdir(args.checkpoint_path):
        if not fn.endswith('.pth'): continue
        idx = int(os.path.splitext(fn)[0].split('_')[-1])  # read the idx of image
        model_paths.append((os.path.join(args.checkpoint_path, fn), idx))

    model_paths.sort(key=lambda x: x[1])  # sort the image by the idx

    model_path, _ = model_paths[-1]
    checkpoint = torch.load(model_path)
    deepsc.load_state_dict(checkpoint)
    print('model load!')

    test_eur = EurDataset('test')
    test_iterator = DataLoader(test_eur, batch_size=args.batch_size, num_workers=0,
                               pin_memory=True, collate_fn=collate_data)

    StoT = SeqtoText(token_to_idx, end_idx)

    print('data load!')

    #bleu_score , sim_score = performance(args, SNR, deepsc)
    bleu_score  = performance(args, SNR, deepsc)
    # weight_matrix_encoder = checkpoint['encoder.embedding.weight']
    # weight_matrix_decoder = checkpoint['decoder.embedding.weight']
  
    # print(" weight_matrix_encoder is: ", weight_matrix_encoder)
    # print(" weight_matrix_decoder is: ", weight_matrix_decoder)
    # print('model load!')
    print("bleu_score is ",bleu_score)
    #print("sim_score is ",sim_score)
    print("vocab is:",args.vocab_file,"checkpoint is:",args.checkpoint_path)


    #similarity.compute_similarity(sent1, real)                             