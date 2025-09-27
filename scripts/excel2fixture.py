import pandas as pd
import json
from pathlib import Path

# 1. 定位文件
xlsx_file = Path(__file__).parent.parent / "课程列表.xlsx"
json_file = Path(__file__).parent.parent / "fixtures" / "teachers.json"

# 2. 读 Excel 并净化列名
df = pd.read_excel(xlsx_file)
df.columns = df.columns.str.strip()          # 去掉列名前后空格

# 3. 按列号取值（绝对保险）
# 第 4 列：开课学院，第 8 列：课程名称，第 5 列：教师姓名
college_idx = 3   # 从 0 开始
course_idx  = 7
teacher_idx = 4

data = []
for _, row in df.iterrows():
    teacher = str(row.iloc[teacher_idx]).strip()
    if teacher in ("", "nan"):
        continue
    college = str(row.iloc[college_idx]).strip()
    course  = str(row.iloc[course_idx]).strip()
    pk = f"{college}-{course}-{teacher}"

    data.append({
        "model": "api.teacher",
        "pk": pk,
        "fields": {
            "college": college,
            "course":  course,
            "name":    teacher
        }
    })

# 4. 写出 json
json_file.parent.mkdir(exist_ok=True)
with json_file.open("w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"✅ 已生成 {json_file} ，共 {len(data)} 条教师记录")
