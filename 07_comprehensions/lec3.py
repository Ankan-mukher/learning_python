# elements=["a","a","b","b","c","c","d"]
# unique_elemts={e for e in elements}
# print(f"{unique_elemts}")

#if it a dictionary 
recipies={
    "Masala chai":["ginger","cardemom","clove"],
    "Elaichi chai":["cardemom","milk"],
    "spicy chai":["ginger","black paper","clove"]
}
unique_spices={items for ingridiants in recipies.values() for items in ingridiants}
print(unique_spices)