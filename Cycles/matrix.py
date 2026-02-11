# matrix = [
#     [1,2],
#     [3,4],
#     [5,6]
# ]

# for row in matrix:
#     for element in row:
#         print(element, end = " ")


# ROWS = 3
# COLS = 2

# matrix = [
#     [1,2],
#     [3,4],
#     [5,6]
# ]

# for i in range(ROWS):
#     for j in range(COLS):
#         print(matrix[i][j], end = " ")
#     print()


# random_matrix = [
#    [1, 2, 3],
#    [7, -1, 2],
#    [123, 2, -1]
# ]
# min_value_rows = []
# min_index_rows = []
# max_value_rows = []
# max_index_rows = []
# for row in random_matrix:
#     min_index = 0
#     min_value = row[min_index]
#     max_index = 0
#     max_value = row[max_index]
#     for index_col in range(len(row)):
#         if row[index_col] < min_value: 
#             min_value = row[index_col]
#             min_index = index_col
#         if row[index_col] > max_value: 
#             max_value = row[index_col]
#             max_index = index_col
#     min_value_rows.append(min_value)
#     min_index_rows.append(min_index)
#     max_value_rows.append(max_value)
#     max_index_rows.append(max_index)
# print("Minimal elements:", min_value_rows)
# print("Their indices:", min_index_rows)
# print("Maximal elements:", max_value_rows)
# print("Their indices:", max_index_rows)

# test_matrix = [
#     [1, 2, 3], 
#     [7, -1, 2],
#     [123, 2, -1]
# ]

# max_index_rows = []

# for row in test_matrix:
#     max_index = 0
#     max_value = row[max_index]
#     for index in range(len(row)):
#         if row[index] > max_value:
#             max_value = row[index]
#             max_index = index

#     max_value_rows.append(max_value)
#     max_index_rows.append(max_index)


# print("Максимальный элемент: ", max_index)

test_matrix = [
    [1, 2, 3], 
    [7, -1, 2],
    [123, 2, -1]
]
max_value_rows = []
max_index_rows = []
for row in test_matrix:
    max_index = 0
    max_value = row[max_index]
    for index_col in range(len(row)):
        if row[index_col] > max_value: 
            max_value = row[index_col]
            max_index = index_col
    max_value_rows.append(max_value)
    max_index_rows.append(max_index)

print("Maximal elements:", max_value_rows)
print("Their indices: ", max_index_rows)