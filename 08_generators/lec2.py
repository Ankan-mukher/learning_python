def infinite_chai_refil():
    count=1
    while True:
        yield f"Refile #{count}"
        count+=1
    
refil=infinite_chai_refil()
user1=infinite_chai_refil()

for _ in range(3):
    print(next(refil))
for _ in range(5):
    print(next(user1))