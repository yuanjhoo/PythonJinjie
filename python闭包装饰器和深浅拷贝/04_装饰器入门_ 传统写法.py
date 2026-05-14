from collections.abc import Callable


def check_login(func:Callable)->Callable:
    def func_inner():
        print("检查登录状态")
        print("登录成功")
        print("----------------------------")
        func()
    return func_inner

def comment():
    print("发表评论")

def payment():
    print("支付中...")

comment = check_login(comment)
comment()

payment = check_login(payment)
payment()