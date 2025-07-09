import json
import random
import os
import shutil


#更新词汇表
# def update_vocab_files():
#     # 读取英语词汇JSON文件内容
#     with open('./europarl/vocab_en98%.json', 'r') as en_file:
#         vocab_en = json.load(en_file)["token_to_idx"]

#     # 读取法语词汇JSON文件内容
#     with open('./europarl/vocab_en.json', 'r') as fr_file:
#         vocab_fr = json.load(fr_file)["token_to_idx"]

#     # 获取英语词汇文件中的键集合
#     en_keys = set(vocab_en.keys())

#     # 找出在法语词汇文件中但不在英语词汇文件中的键
#     fr_exclusive_keys = [key for key in vocab_fr.keys() if key not in en_keys]

#     # 获取要替换/添加的键值对数量，这里取英语词汇文件中键值对数量的10%（可根据需求调整比例）
#     #num_to_update = len(vocab_en)*3 //10 
#     num_to_update = 100
#     if num_to_update == 0:
#         num_to_update = 1

#     # 随机选择在法语词汇文件中但不在英语词汇文件中的键值对
#     selected_fr_keys = random.sample(fr_exclusive_keys, num_to_update)
#     print( selected_fr_keys)
#     selected_fr_key_value_pairs = {key: vocab_fr[key] for key in selected_fr_keys}

#     # 随机选择英语词汇文件中原有的键值对
#     en_keys_to_remove = random.sample(list(vocab_en.keys()), num_to_update)

#     # 构建更新后的英语词汇字典
#     updated_vocab_en = {}
#     for key in vocab_en.keys():
#         if key not in en_keys_to_remove:
#             updated_vocab_en[key] = vocab_en[key]
#     updated_vocab_en.update(selected_fr_key_value_pairs)

#     # 将更新后的英语词汇字典写回英语词汇JSON文件
#     with open('./europarl/vocab_en98%.json', 'r+') as en_file:
#         en_file.seek(0)
#         json.dump({"token_to_idx": updated_vocab_en}, en_file, indent=4)
#         en_file.truncate()

# if __name__=="__main__":
#    update_vocab_files()


def re_sort():
#重新排序

# 读取JSON文件内容
    with open('./europarl/vocab_en98%.json', 'r') as file:
        data = json.load(file)

# 获取token_to_idx字典
    token_to_idx = data["token_to_idx"]

# 获取所有键并进行排序（假设键是唯一的，若不唯一需根据实际情况处理重复键问题）
    sorted_keys = sorted(token_to_idx.keys())

# 重新构建按照顺序排列值的字典
    new_token_to_idx = {}
    for index, key in enumerate(sorted_keys, start=0):
        new_token_to_idx[key] = index


# 更新原数据中的token_to_idx字典
    data["token_to_idx"] = new_token_to_idx

# 将更新后的数据写回JSON文件
    with open('./europarl/vocab_en98%.json', 'w') as file:
        json.dump(data, file, indent=4)
if __name__=="__main__":
  re_sort()








#删除对应文件夹中的文件,指定删除包含某个字符的文件
# import os
# import random

# def delete_random_files_with_substring(folder_path, num_files_to_delete,substring):
#     # 获取文件夹中所有包含特定子字符串的文件的列表
#     files_with_substring = [f for f in os.listdir(folder_path) 
#                             if os.path.isfile(os.path.join(folder_path, f)) and substring not in f]
#     # 如果包含特定子字符串的文件数量小于要删除的文件数量，则删除所有这些文件
#     if len(files_with_substring) <= num_files_to_delete:
#         for f in files_with_substring:
#             os.remove(os.path.join(folder_path, f))
#         print(f"All files have been deleted.")
#     else:
#         # 随机选择要删除的文件
#         files_to_delete = random.sample(files_with_substring, num_files_to_delete)
        
#         # 删除这些文件
#         for f in files_to_delete:
#             os.remove(os.path.join(folder_path, f))
#             #print(f"Deleted file: {f}")
#         print("finish delete")

# # 使用示例
# folder_path = './txt/en_98%'  # 替换为你的文件夹路径
# substring = 'lv'  # 你想要搜索的子字符串
# num_files_to_delete = 100  # 你想要删除的文件数量
# delete_random_files_with_substring(folder_path, num_files_to_delete,substring)

# ##复制一个文件夹中的文件到另一个文件夹
# import os
# import shutil
# import random

# def copy_files(src_folder, dest_folder, num_files_to_copy):
#     # 获取源文件夹中所有文件的列表
#     files = [f for f in os.listdir(src_folder) if os.path.isfile(os.path.join(src_folder, f))]
    
#     # 如果源文件夹中的文件数量小于要复制的文件数量，则复制所有文件
#     if len(files) <= num_files_to_copy:
#         for f in files:
#             shutil.copy(os.path.join(src_folder, f), dest_folder)
#             print(f"Copied file: {f}")
#     else:
#         # 随机选择要复制的文件
#         files_to_copy = random.sample(files, num_files_to_copy)
    
#         # 复制这些文件
#         for f in files_to_copy:
#             name, ext = os.path.splitext(f)
            
#         # 在扩展名前加上前缀'fr'
#             new_filename = f"{name}lv{ext}"
#             shutil.copy(os.path.join(src_folder,f), os.path.join(dest_folder, new_filename))
#             # print(f"Copied file: {f}")
#         print("finish copy")

# # 确保目标文件夹存在，如果不存在则创建
# def ensure_folder_exists(folder):
#     if not os.path.exists(folder):
#         os.makedirs(folder)

# # 使用示例
# src_folder = './txt/lv'  # 替换为你的源文件夹路径
# dest_folder = './txt/lv_used'  # 替换为你的目标文件夹路径
# num_files_to_copy = 500  # 你想要复制的文件数量

# ensure_folder_exists(dest_folder)
# copy_files(src_folder, dest_folder, num_files_to_copy)




# # 查看重复的键
# import json

# def count_duplicate_keys(file1_path, file2_path):
#     with open(file1_path, 'r') as f1:
#         data1 = json.load(f1)
#     with open(file2_path, 'r') as f2:
#         data2 = json.load(f2)

#     set1 = set(data1.get("token_to_idx", {}).keys())
#     set2 = set(data2.get("token_to_idx", {}).keys())

#     common_keys = set1 & set2
#     return len(common_keys)

# # 使用示例，替换成你实际的两个JSON文件路径
# #file_path_1 = "./europarl/vocab_fren10_1129.json"
# file_path_1 = "./europarl/vocab_entest.json"
# file_path_2 = "./europarl/vocab_en.json"
# duplicate_key_count= count_duplicate_keys(file_path_1, file_path_2)
# print(f"两个JSON文件中重复键的数量为: {duplicate_key_count}")



# #对比两个json文件大小
# def get_all_keys(data):
#     keys = []
#     if isinstance(data, dict):
#         for key, value in data.items():
#             keys.append(key)
#             keys.extend(get_all_keys(value))
#     elif isinstance(data, list):
#         for item in data:
#             keys.extend(get_all_keys(item))
#     return keys

# def count_different_keys(json_file1_path, json_file2_path):
#     with open(json_file1_path, 'r') as file1:
#         data1 = json.load(file1)
#     with open(json_file2_path, 'r') as file2:
#         data2 = json.load(file2)

#     keys1 = set(get_all_keys(data1))
#     keys2 = set(get_all_keys(data2))

#     different_keys = keys1.symmetric_difference(keys2)
#     return len(different_keys)







# #统计一个文件夹中的文件数

def count_txt_files(folder_path):
    count = 0
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith('.txt'):
                count += 1
    return count

# 这里替换为你实际的文件夹路径
folder_path = './txt/en_98%'
txt_file_count = count_txt_files(folder_path)
print(f"文件夹中.txt文件的数量是: {txt_file_count}")



# #统计一个文件夹中包含某特殊字符的文件数
# def count_files_with_special_char(folder_path, special_char):
#     count = 0
#     for root, dirs, files in os.walk(folder_path):
#         for file in files:
#             if special_char in file:
#                 count += 1
#     return count


# # 指定文件夹路径，可替换为你实际的文件夹路径
# folder_path = "txt/en_tenpercentage1201/en"
# # 指定特殊字符
# special_char = "lv"
# result = count_files_with_special_char(folder_path, special_char)
# print(f"包含特殊字符 {special_char} 的文件个数为: {result}")




 