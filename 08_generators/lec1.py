def serve_chai():
    yield "cup 1 :masala chai"
    yield "cup2  :Ginger chai"
    yield "cup 3 :Elaich chai"
    
stall=serve_chai()
for i in stall:
    print(i)  
    print("abccd")