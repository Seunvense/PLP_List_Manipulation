my_list = []
my_list.append(10)
my_list.append(20)
my_list.append(40)
my_list.append(30)

#my_list[1] = 15

my_list.insert(1, 15)

''' 
second_list = []
second_list.append(50)
second_list.append(60)
second_list.append(70)

'''

#merged_list = my_list + second_list

my_list.extend([50, 60, 70])

#my_list.pop(-1)

my_list.pop()

my_list.sort()

index_of_30 = my_list.index(30)

print(index_of_30)

#print(my_list[3])
#print(second_list)

#print(merged_list)