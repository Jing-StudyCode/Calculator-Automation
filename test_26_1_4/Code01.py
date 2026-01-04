# f = open("D:\cc.txt","r",encoding = "UTF-8")
# print("------------------------------------")
# lines = f.readlines()
# print(f"lines对象的类型:{type(lines)}")
# print(f"line对象的内容是:{lines}")

# readline()方法：一次读取一行的内容
# f = open("D:\cc.txt","r",encoding="UTF-8")
# content = f.readline()
# print(f"第一行:{content}")
# content = f.readline()
# print(f"第二行:{content}")
# f.close()

# # for循环读取文件行
# count = 0
# for line in open("D:\cc.txt","r",encoding = "UTF-8"):
#     print(line)
#     count+=1
# print(count)