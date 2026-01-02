ItemInCart = 2

# if (ItemInCart !=2):
#     raise Exception("Product cart count not matching")
# else:
#     print("Product added")

assert(ItemInCart == 2)

try:
    with open('text.txt', 'r') as f:
        content = f.read()
        print(content)

except Exception as e:
    print(e)

finally:
    print("Cleanup resources")