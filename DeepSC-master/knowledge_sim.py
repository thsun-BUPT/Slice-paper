# 查看重复的键
import json


def count_duplicate_keys(file2_path):
    file1_path = "./europarl/vocab_en.json"
    with open(file1_path, 'r') as f1:
        data1 = json.load(f1)
    with open(file2_path, 'r') as f2:
        data2 = json.load(f2)

    set1 = set(data1.get("token_to_idx", {}).keys()) #original data
    set2 = set(data2.get("token_to_idx", {}).keys())

    common_keys = set1 & set2
    knowledge_match= 100*len(common_keys)/len(set1)
    return knowledge_match



