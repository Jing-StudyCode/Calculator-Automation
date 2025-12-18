# my_list = [1,2,3,4,5]
# my_tuple = (1,2,3,4,5)
# my_dict = {'key1':1,'key2':2,'key3':3,'key4':4,'key5':5}
# my_str = "abcdefg"
# my_set = {1,2,3,4,5}
# for i in my_list:
#     print(i)
# print("\n")
# for tuple in my_tuple:
#     print(tuple)
# for dict in my_dict:
#     print(f"{dict}对应的值是:{my_dict[dict]}")
# print("\n")
# for str in my_str:
#     print(str)
# print("\n")
# for set in my_set:
#     print(set)
# print(f"my_list中的最大值是:{max(my_list)}")
# print(f"my_tuple中的最大值是:{max(my_tuple)}")
# print(f"my_dict中的最大值是:{max(my_dict)}")
# print(f"my_str中的最大值是:{max(my_str)}")
# print(f"my_set中的最大值是:{max(my_set)}")
# print(f"my_list中的最小值是:{min(my_list)}")
# print(f"my_tuple中的最小值是:{min(my_tuple)}")
# print(f"my_dict中的最小值是:{min(my_dict)}")
# print(f"my_str中的最小值是:{min(my_str)}")
# print(f"my_set中的最小值是:{min(my_set)}")
# 转换成列表
# my_list = [1,2,3,4,5]
# my_tuple = (1,2,3,4,5)
# my_dict = {'key1':1,'key2':2,'key3':3,'key4':4,'key5':5}
# my_str = "abcdefg"
# my_set = {1,2,3,4,5}
# print(f"my_list转换成集合后{list(my_list)}")
# print(f"my_tuple转换成集合后{list(my_tuple)}")
# print(f"my_dict转换成集合后{list(my_dict)}")
# print(f"my_set转换成集合后{list(my_set)}")
# print(f"my_str转换成集合后{list(my_str)}")
# my_list = [3,2,5,4,1]
# my_tuple = (4,2,5,3,1)
# my_dict = {'key3':1,'key2':2,'key1':3,'key5':4,'key4':5}
# my_str = "dcbaghkl"
# my_set = {2,3,4,5,1}
# # print(f"排成升序后:{sorted(my_list)}")
# # print(f"排成升序后:{sorted(my_tuple)}")
# # print(f"排成升序后:{sorted(my_dict)}")
# # print(f"排成升序后:{sorted(my_str)}")
# # print(f"排成升序后:{sorted(my_set)}")
# print(f"排成降序序后:{sorted(my_list,reverse = True)}")
# print(f"排成降序后:{sorted(my_tuple,reverse = True)}")
# print(f"排成降序后:{sorted(my_dict,reverse = True)}")
# print(f"排成降序后:{sorted(my_str,reverse = True)}")
# print(f"排成降序后:{sorted(my_set,reverse = True)}")
#函数多返回值
def test_return():
    return 1,2,3
x,y,z = test_return()
print(x)
print(y)
print(z)
