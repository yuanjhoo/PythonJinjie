def func_out(num1):
    def func_in(num2):
        sum = num1+num2
        print(f"和为：{sum}")
    return func_in

fn_in = func_out(10)
fn_in(1)
fn_in(1)
fn_in(1)