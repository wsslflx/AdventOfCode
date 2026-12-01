import numpy as np

numbers = np.loadtxt("input01.txt", dtype=int)

unique, counts = np.unique(numbers, return_counts=True)

d = dict(zip(unique, counts))
sorted_d = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))
top3=(list(sorted_d)[:3])
result = top3[0]*top3[1]*top3[2]
print(result)


sorted_d_asc = dict(sorted(d.items(), key=lambda item: item[1], reverse=False))
bottom3=(list(sorted_d_asc)[:3])
result_asc = bottom3[0]*bottom3[1]*bottom3[2]
print(result_asc)