from collections.abc import Callable



def my_decorator(fn_boj:Callable)->Callable:
    def func_inner(a,b):
        print("正在计算中")
        print("----------------------------")
        return fn_boj(a,b)
    return func_inner

@my_decorator
def get_sum(a,b):
    return a+b


print(get_sum(1,3))