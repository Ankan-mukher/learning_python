def chai_counter():
    chai_order="lemon"
    def chai_maker():
        chai_order="ginger"
        print(f"inner fn:-> {chai_order}")
    chai_maker()
    print(f"outer fn:->{chai_order}")
chai_counter()
chai_order="Tulsi"
print(chai_order)