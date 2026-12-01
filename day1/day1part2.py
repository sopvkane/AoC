#day 1 part 2 - find the most commonly occuring IDs in list that is more robust for larger lists

with open('input_ids.txt', 'r') as id_file:
    ids = [int(value) for value in id_file.read().split()]

#create dictionary to hold counts of each ID
id_counts = {}

for current_id in ids:
    if current_id not in id_counts:
        id_counts[current_id] = 1
    else:
        id_counts[current_id] += 1

ordered_list = sorted(id_counts.items(), key=lambda x: x[1], reverse=False)[:3]
print("Final multiplied value: ", ordered_list[0][0] * ordered_list[1][0] * ordered_list[2][0])

#benefit, this method only scans the list once, and counts each ID as it is encountered, making it more efficient for larger lists.