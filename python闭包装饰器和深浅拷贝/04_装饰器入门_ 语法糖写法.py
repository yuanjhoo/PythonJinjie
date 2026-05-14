from collections.abc import Callable


def check_login(func:Callable)->Callable:
    def func_inner():
        print("检查登录状态")
        print("登录成功")
        print("----------------------------")
        func()
    return func_inner

@check_login
def comment():
    print("发表评论")

@check_login
def payment():
    print("支付中...")

comment()
payment()

print("********************************")


def my_decorator(fn_boj:Callable)->Callable:
    def func_inner():
        print("正在计算中")
        print("----------------------------")
        fn_boj()
    return func_inner

@my_decorator
def get_sum():
    a = 19
    b = 20
    print(f"和为：{a+b}")

get_sum()