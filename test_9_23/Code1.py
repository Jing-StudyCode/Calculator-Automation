# sum = 0
# for i in range(1,101):
#     sum+=i
# print(f'sum = {sum}')
# sum = 0
# for i in range(200,301):
#     sum += i
# print(f'sum = {sum}')
# sum = 0
# for i in range(1,1001):
#     sum += i
# print(f'sum = {sum}')
# def CalSum(begin,end):
#     sum = 0
#     for i in range(begin,end):
#         sum += i
#     return sum
# print(CalSum(1,101))
# print(CalSum(200,301))
# print(CalSum(1,1001))
# def GetSumAndDif(x,y):
#     return x + y, x - y
# sum,dif=GetSumAndDif(100,200)
# print(f'sum = {sum},dif = {dif}')
# sum,dif=GetSumAndDif(1000,200)
# print(f'sum = {sum},dif = {dif}')
# _,dif=GetSumAndDif(200,100)
# print(dif)
# def test():
#     print('do something...')
#     print('do something...')
#     print('do something...')
# # test()
# def factor(n):
#     if n == 1:
#         return 1
#     return n * factor(n-1)
# # print(factor(1))
# #默认参数
# def Add(data,val=1):
#     return data + val
# print(Add(10))
# print(Add(10,2))
#变长参数
#单个星号*表示这个函数可以接收任意数量的位置参数。这些传入的参数在函数内部会被打包成一个名为arg的元组，在循环中
#打印出元组arg的第i个元素
# def Func(*arg):
#     n = len(arg)
#     for i in range(n):
#         print(arg[i])
# # Func(1)
# Func(4,5,6)
# f = open("E:\\Practice\\test.txt","w")
# # print(f.read(5))
# f.write('eeee')
# f.close()
# f = open("E:\\Practice\\test.txt","r")
# for line in f:
#     print(line)
# f.close()
# f = open("E:\\Practice\\test.txt","a")
# f.write("cccccc")
# f.close()
# f = open("E:\\Practice\\test.txt","r")
# for line in f:
#     print(line)
# f.close()
# with open("E:\\Practice\\test.txt","r")as f:
#     line = f.readline()
#     print(line)