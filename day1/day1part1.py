#day 1 part 1 - find the most commonly occuring IDs in list

with open('input_ids.txt', 'r') as id_file:
    ids = [int(value) for value in id_file.read().split()]

#create dictionary to hold counts of each ID
id_counts = {}

for current_id in ids:
    if current_id not in id_counts:
        count = ids.count(current_id) #count the number of times the current ID appears in the list
        id_counts[current_id] = count

print(f'Total unique IDs: {len(id_counts)}')
print(id_counts)

ordered_list = sorted(id_counts.items(), key=lambda x: x[1], reverse=True)[:3]
print("Final multiplied value: ", ordered_list[0][0] * ordered_list[1][0] * ordered_list[2][0])
#downside count scans the entire list for each unique ID, which is inefficient for larger lists.