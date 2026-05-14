from collections.abc import Callable



def my_decorator(fn_boj:Callable)->Callable:
    def func_inner(a,b):
        print("正在计算中")
        print("----------------------------")
        fn_boj(a,b)
    return func_inner

@my_decorator
def get_sum(a,b):
    print(f"和为：{a+b}")

get_sum(10,23)