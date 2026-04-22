menu=[
    "Masala chai",
    "Iced lemon tea",
    "Green Tea",
    "Iced peach Tea",
    "Ginger chai"
]

iced_tea=[tea for tea in menu if "Iced"in tea]
print(f"{iced_tea}")