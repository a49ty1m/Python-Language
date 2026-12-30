# Use `enumerate()` to print each item in a list along with its index — avoid a manual counter variable.

food_list =['Pizza','Burger','pasta', 'biryani', 'dosa', 'idli']

for i in range(len(food_list)):
    print(i, "-", food_list[i])
#enumerate() does the same thing as this code, but it is more efficient and easier to read. It automatically keeps track of the index for you, so you don't have to manually increment a counter variable.

for x in enumerate(food_list):
 #what enumerate() does is it takes a list and returns an enumerate object, which is an iterator that produces pairs of index and value for each item in the list. So in this case, it will pair 0 with "Pizza", 1 with "Burger", 2 with "pasta", and so on. The output will be a list of tuples, where each tuple contains the index and the corresponding value from the input list.
    print(x)


for index, food in enumerate(food_list, start=1):
 #enumerate() starts with zero so we use start=1 to start the index from 1 instead of 0. This is useful when you want to display the index in a more human-readable format, such as when printing a list of items for a user to select from.
    print(index, "-", food)