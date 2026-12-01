list1 = [99,64,78,52,16,49,448,564,23494,11,9447,6515,32151,41,7,151,1511,115,5151,511]
max_num = list1[0]
min_num = list1[0]
total_sum = 0

for i in list1:

    total_sum += i
    min_val -= i
    
    if i > max_num: 
        max_num = i
        

    if i < min_num:
        min_num = i

print("Maximum Number: ", max_num)
print("Minumum Number: ", min_num)
print("Maximum Value: ", total_sum)
