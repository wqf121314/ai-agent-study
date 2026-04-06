import numpy as np
"""
余弦相似度算法介绍与实现

余弦相似度（Cosine Similarity）是一种常用的相似度度量方法，广泛应用于：
- 文本相似度计算
- 推荐系统
- 信息检索
- 向量空间模型
- 03RAG（检索增强生成）中的文档检索

原理：
余弦相似度通过计算两个向量的夹角余弦值来衡量它们的相似程度。
公式：cos(θ) = (A · B) / (||A|| × ||B||)
其中：
- A · B 表示向量A和B的点积
- ||A|| 和 ||B|| 分别表示向量A和B的模（长度）
- 结果范围：[-1, 1]，值越接近1表示越相似，越接近-1表示越不相似

优点：
1. 不受向量长度影响，只关注方向
2. 对高维稀疏向量效果好
3. 计算效率高
"""

# 点积, 计算2个向量的点积， 2个向量同维度数字乘积之和
def get_dot(vec_a, vec_b):
    if len(vec_a) != len(vec_b):
        raise ValueError("2个向量必须维度数据相同")
    dot_sum = 0
    for a, b in zip(vec_a, vec_b):
        dot_sum += a * b

    return dot_sum

# 单个向量的模长，对向量的每个数字求平方后，在求和，然后再开根号
def get_norm(vec):
    sum_square = 0
    for v in vec:
        sum_square += v * v
    # 开根号
    return np.sqrt(sum_square)

# 余弦相似度，2个向量的点积 除以 2个向量模长的乘积
def cosine_sim(vec_a, vec_b):
   result = get_dot(vec_a, vec_b)/(get_norm(vec_a)*get_norm(vec_b))
   return result

if __name__ == '__main__':
   vec_a= [0.5, 0.5]
   vec_b = [0.7, 0.7]
   vec_c= [0.7, 0.5]
   vec_d= [-0.6, -0.5]

   print("ab:",cosine_sim(vec_a, vec_b))
   print("ac:",cosine_sim(vec_a, vec_c))
   print("ad:",cosine_sim(vec_a, vec_d))
