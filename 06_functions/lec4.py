def fn():
    a=13
    def fn1():
       nonlocal a
       a=15
    fn1()
    print(a)
fn()
