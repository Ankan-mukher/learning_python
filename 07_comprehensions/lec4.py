tea_prices_INR={
    "Masala Tea":40,
    "Green Tea":200,
    "Lemon Tea":400
}
tea_prices_usd={item:price/80 for item,price in tea_prices_INR.items()}
print(tea_prices_usd)