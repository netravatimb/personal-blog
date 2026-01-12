from pydantic import BaseModel

class DonorCreate(BaseModel):
    name: str
    email: str
    phone: str
    blood_type: str
    organs: str
    location: str
