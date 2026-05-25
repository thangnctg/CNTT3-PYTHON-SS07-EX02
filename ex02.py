transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

data = transaction.strip().split("|")

name = data[0].strip().title()
course = data[1].strip()
amount = int(data[2].strip())
status = data[3].strip().upper()

print("Học viên:", name)
print("Khóa học:", course)
print(f"Số tiền: {amount:,} VND")
print("Trạng thái:", status)