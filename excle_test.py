import pandas as pd

# 读入文件
data = pd.read_excle("shuju.xlsx")
data["year"] = data['type'].apply(lambda x:x.split("/")[].strip())
data["c"] = data['type'].apply(lambda x:x.split("")[].strip())
data["t"] = data['type'].apply(lambda x:x.split("")[].strip())
write = pd.ExcleWriter('type.xlsx')
data.to_excle(writer,sheet_name = "原始数据")
writer.close()

# print(data[data["c"] == "中国"])

# 根据年限分割
# for i in data['year'].unique:
#     # print(i)
# # 把 year 一列提取出来，并把不同年份放到不同的表单里，表单用年份命名
#     data[data['year'] == i].to_excle(writer,sheet_name = i)
# writer.close()

# 根据类型分割
# print(data[data['t'].str.contains('科幻')])

type_list = set(z for i in data['t'] for z in i.split(' '))
# 效果等同于：
# type_list = []
# for i in data['t']:
#     for z in i.split(' '):
#         type_list.append(z)
# set(type_list) # 去重
# type_list.remove('某列') # 删掉某列
for ty in type_list:
    data[data['t'].str.contains(ty)].to_excle(writer,sheet_name = ty)
writer.close()
