def chai_customer():
    print("what chai would you like to have sir ?")
    order=yield
    while True:
        print(f"the order is preaparing for : {order}")
        order=yield

stall=chai_customer()
next(stall)
stall.send("samosa")