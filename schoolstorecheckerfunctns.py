items=["pencil", "eraser", "sharpner", "glue"]
stock_count=[12 ,0 , 9 ,4]

items_inventory={item: count for item, count in zip(items, stock_count)}
print("Full Inventory", items_inventory)

in_stock_items= (item for item in items if item[stock_count]>0)
print("Item in stock", in_stock_items)

choosen_item=input("What Item do you wish to buy?")

if choosen_item not in items_inventory or items_inventory[choosen_item]==0:
    print("Item not in stock!")
    exit()

prices=[10,20,25,30]
markup=input()

markedup_prices=list(map(lambda p: p + markedup_prices ))

print("Marked up prices!", markedup_prices)




