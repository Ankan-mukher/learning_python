a=13
def fn():
    def fn1():
        global a
        a=15
    fn1()
fn()
print(a)        
    