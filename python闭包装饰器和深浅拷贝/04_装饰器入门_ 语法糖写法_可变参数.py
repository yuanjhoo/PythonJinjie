from collections.abc import Callable



def my_decorator(fn_boj:Callable)->Callable:
    def func_inner(*args,**kwargs):
        print("正在计算中")
        print("----------------------------")
        return fn_boj(*args,**kwargs)
    return func_inner

@my_decorator
def get_sum(*args,**kwargs):
    """
    计算数字元组和字典v之和
    :param args:数字元组
    :param kwargs:字典v
    :return:和
    """
    # sum=0
    # for i in args:
    #     sum+=i
    # for v in kwargs.values():
    #     sum+=v
    # return sum
    return sum(args)+sum(kwargs.values())

r = get_sum(1,2,10,a=1,b=2,c=3)
print(r)