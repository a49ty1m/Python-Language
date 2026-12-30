# Use `zip()` to pair two lists of equal length and print each pair on one line.

names = ["Alice", "Bob", "Charls", "Deekon"]
roll_nums = [101, 102, 103, 104]
branches = ["CSE", "ECE", "MECH", "CIVIL"]

for i in range(len(names)):
    print(names[i], "-", roll_nums[i], "-", branches[i])
#zip() does the same thing as the above code, but it is more efficient and easier to read. It also allows you to iterate over multiple lists at once, which can be useful in many situations.


for x in zip(names, roll_nums, branches):
    #what zip() does is it takes the first element from each list and pairs them together, then takes the second element from each list and pairs them together, and so on. So in this case, it will pair "Alice" with 101 and "CSE", then "Bob" with 102 and "ECE", and so on. The output will be a list of tuples, where each tuple contains one element from each of the input lists.
    print(x)    

for name, roll_num, branch in zip(names, roll_nums, branches):
    print(name, "-", roll_num, "-", branch)
