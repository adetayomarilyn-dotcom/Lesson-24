se_t = {2, 5, 3, 6, 7, 9}
se_t2 = {4, 6, 8, 2, 1, 9}
print(se_t)
print(se_t2)
union_set = se_t.union(se_t2)
intersection_set = se_t.intersection(se_t2)
difference_set = se_t.difference(se_t2)
print("The union of the sets is:", union_set)
print("The intersection of the sets is:", intersection_set)
print("The difference of the sets is:", difference_set)
se_t.add(-10)
se_t.add(-1)
se_t.add(1)
print(se_t)