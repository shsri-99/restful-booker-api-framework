from typing import Optional
from pydantic import BaseModel,Field

class BookingDates(BaseModel):
    checkin: str
    checkout: str

class BookingResponse(BaseModel):
    firstname: str
    lastname:str
    totalprice: int = Field(gt=0)
    depositpaid :bool
    bookingdates: BookingDates
    additionalneeds: Optional[str] = None

class CreateBookingResponse(BaseModel):
    bookingid : int
    booking : BookingResponse

class TokenResponse(BaseModel):
    token : str = Field(min_length=1)
