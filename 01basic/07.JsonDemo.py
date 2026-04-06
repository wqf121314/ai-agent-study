import json

# 将python的字典或列表转换为Json对象
d={"产品": "笔记本电脑", "价格": 5999, "库存": 50}
print(d) # 字典

s=json.dumps(d,ensure_ascii=False)
print(s) # json 字符串


list1 = [
    {"产品": "笔记本电脑", "价格": 5999, "库存": 50},
    {"产品": "智能手机", "价格": 3999, "库存": 100},
    {"产品": "平板电脑", "价格": 2999, "库存": 30}
]
print(list1)
list2 = json.dumps(list1,ensure_ascii=False)
print(list2)

# 将Json字符串转化为python对象
json_str = '{"产品": "笔记本电脑", "价格": 5999, "库存": 50}';
json_array_str = '[{"产品": "笔记本电脑", "价格": 5999, "库存": 50},{"产品": "智能手机", "价格": 3999, "库存": 100},{"产品": "平板电脑", "价格": 2999, "库存": 30}]'

res_dict = json.loads(json_str)
print(res_dict,type(res_dict))

res_list = json.loads(json_array_str)
print(res_list,type(res_list))