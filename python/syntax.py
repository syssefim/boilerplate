hashmap = {}

my_list = [10, 20, 30, 40]
last_item = my_list[-1] # last_item is now 40
reverse_list = my_list[::-1] # [40, 30, 20, 10]

my_list = ["apple", "banana", "cherry"]
length = len(my_list)





for index in my_list:
    print(index) # apple, banana, cherry

for index in range(len(my_list)):
    print(index) # 0, 1, 2
    print(my_list[index]) # apple, banana, cherry

for index, item in enumerate(my_list):
    print(index, item) # 0 apple, 1 banana, 2 cherry





