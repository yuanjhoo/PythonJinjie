from collections.abc import Callable



def my_decorator(fn_boj:Callable)->Callable:
    def func_inner():
        print("正在计算中")
        print("----------------------------")
        return fn_boj()
    return func_inner

@my_decorator
def get_sum():
    a = 19
    b = 20
    return a+b


print(get_sum())