# my_set = {'hello','world','python','it'}
# my_set_empty = {}
# print(f"my_set的内容是:{my_set},类型是:{type(my_set)}")
# print(f"my_set的内容是：{my_set_empty},类型是:{type(my_set_empty)}")
# my_set.add('code')
# print(f"add之后my_set的内容是:{my_set}")
# my_set.add("python")
# print(f"再多加一个python之后my_set的内容是：{my_set}")
# my_set.remove('python')
# print(f"remove之后内容是{my_set}")
# my_list = ['黑马','船只','黑马','船只','itheima','itcast','itheima','itcast','best']
# set1 = set()
# for i in my_list:
#     set1.add(i)
# print(set1)
# my_dict1 = {"王力宏":99,"周杰伦":88,"林俊杰":77}
# my_dict2 = {}
# my_dict3 = {}
# #可以定义重复key的字典吗
# print(f"dict1的字典内容是:{my_dict1}")
# #从字典中基于key获取value
# score = my_dict1['王力宏']
# print(f"王力宏的分数是:{score}")
# my_set1 = {"小红":{'语文':77,"数学":66,"英语":33},"小杰":{'语文':88,'数学':86,'英语':55},"小林":{'语文':99,'数学':88,'英语':100}}
# print(f"学生的考试信息是:{my_set1}")
# print(f"小红的语文成绩:{my_set1['小红']['语文']}")
# my_dict = {'周杰伦':99,"林俊杰":88,"张学友":77}
# #新增元素
# my_dict['张信哲'] = 66
# print(f"字典经过新增元素后:{my_dict}")
# #更新元素
# my_dict['周杰伦'] = 88
# print(f"字典经过更新后:{my_dict}")
# #删除元素
# score = my_dict.pop("周杰伦")
# print(f"字典中移除了一个元素,{my_dict},周杰伦的考试分数为:{score}")
# print(score)#既可以删除，又可以得到被删除的值
# #清空元素,clear
# my_dict.clear()
# print(f"字典被清空了,内容是{my_dict}")
# my_dict = {'周杰伦':99,"林俊杰":88,"张学友":77}
# dict_keys = my_dict.keys()
# dict_values = my_dict.values()
# print(f"字典my_dict的全部key分别是:{dict_keys}")
# print(f"字典my_dict的全部value分别是:{dict_values}")
# my_dict = {'周杰伦':99,"林俊杰":88,"张学友":77}
# keys = my_dict.keys()
# for key in keys:
#     print(f"字典的key是{key}")
#     print(f"字典的value是:{my_dict[key]}")
# for key in my_dict:
#     print(f"2字典的key是:{key}")
#     print(f"2字典的value是:{my_dict[key]}")
# print(f"字典的元素数量有{len(my_dict)}")
my_dict = {
    '王力宏':{'部门':"科技部","工资":3000,"级别":1},
    '周继伦':{'部门':"市场部","工资":5000,"级别":2},
    "林俊杰":{'部门':"市场部","工资":7000,"级别":3},
    '张学友':{'部门':"科技部","工资":4000,"级别":1},
    '刘德华':{'部门':"市场部","工资":6000,"级别":2}}
for key in my_dict:
    if my_dict[key]["级别"] == 1:
        my_dict[key]["级别"] += 1
        my_dict[key]["工资"] += 1000
for key in my_dict:
    print(f"员工{key}对应的基础信息是:{my_dict[key]}")

