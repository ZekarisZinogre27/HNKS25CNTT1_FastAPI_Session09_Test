from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()

flights_db = [ 
    {"id": 1, "flight_number": "VN-213", "destination": "Da Nang", "available_seats": 45, "status": "scheduled"}, 
    {"id": 2, "flight_number": "VJ-122", "destination": "Phu Quoc", "available_seats": 12, "status": "scheduled"} 
]

class RequestBody(BaseModel):
    flight_number: str = Field(...,min_length=5,max_length=10,description="Bắt buộc, độ dài từ 5 đến 10 ký tự")
    destination: str = Field(...,min_length=1,description="Bắt buộc, không được để trống.")
    available_seats: int = Field(...,ge=1,description="Bắt buộc, số ghế trống phải lớn hơn hoặc bằng 1.")
    status: str = Field(...)

@app.get("/flights/list")
def get_flights():
    if len(flights_db) != 0:
        return flights_db
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Not Found"
    )
    
@app.post("/flights/create,{flight_id}", status_code=status.HTTP_201_CREATED)
def post_flights(flight_id: int,Body: RequestBody):
    for i in flights_db:
        if i["id"] == flight_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Lỗi: Số hiệu chuyến bay này đã tồn tại trên hệ thống điều hành!"
            )
        newflight ={
            "id": len(flights_db)+1,
            "flight_number": Body.flight_number,
            "destination": Body.destination,
            "available_seats": Body.available_seats,
            "status": Body.status
        }
    flights_db.append(newflight)
    return flights_db

@app.delete("/flights/delete,{flight_id}", status_code=status.HTTP_200_OK)
def delete_flights(flight_id: int):
    for i in flights_db:
        if i["id"] != flight_id:
            del flights_db[i]
            return 
        raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Lỗi: Không tìm thấy mã chuyến bay yêu cầu để hủy!"
            )
    return flights_db