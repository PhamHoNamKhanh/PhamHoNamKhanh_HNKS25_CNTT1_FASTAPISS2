""" 
    Phần 1: Phân tích lỗi
    Endpoint hiện tại trong source code: /student.
    Vì sao GET /students bị 404: Vì trong code chưa định nghĩa route /students
    Tên endpoint /student chưa phù hợp: /student mang nghĩa chỉ một sinh viên, không đúng yêu cầu lấy danh sách nhiều sinh viên
    Dòng return students[0] chưa đúng: Chỉ trả về một phần tử đầu tiên, không phải toàn bộ danh sách
    API đúng theo yêu cầu khách hàng: GET /students
 """

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_students():
    return students
