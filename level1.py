grid = []
num = 1

for i in range(3):
    row = []
    for j in range(3):
        row.append(num)
        num += 1
    grid.append(row)

print("Generated 3x3 Grid:\n")

for row in grid:
    print(" | ".join(str(x) for x in row))

search_num = int(input("\nEnter number to search: "))

exists = any(search_num in row for row in grid)

if exists:
    print("Result: Number is present in the grid")
else:
    print("Result: Number is NOT present in the grid")

print("\nRow-wise Sum:")

for idx, row in enumerate(grid, start=1):
    total = 0
    for value in row:
        total += value
    print(f"Row {idx} → {total}")

flat_list = [item for sublist in grid for item in sublist]

duplicates = len(flat_list) != len(set(flat_list))

if duplicates:
    print("\nGrid contains duplicate values")
else:
    print("\nAll values in the grid are unique")

print("\nProgram Completed Successfully!")