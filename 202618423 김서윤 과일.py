def count_fruits(fruit_list):
    count = {}
    for fruit in fruit_list:
        count[fruit] = count.get(fruit, 0) + 1
    return count

fruits = ["사과", "바나나", "사과", "포도", "바나나", "사과"]
print(count_fruits(fruits))