from task10 import prizes_by_category

matrix = prizes_by_category("nobel.db")
print(len(matrix), len(matrix[0]))

print(
    f"shape={len(matrix)}x{len(matrix[0])} "
    f"sum={sum(sum(row) for row in matrix)} "
    f"top_left={matrix[0][0]} "
    f"bottom_right={matrix[-1][-1]}"
)
