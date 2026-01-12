from fastapi import APIRouter, Depends
from sqlalchemy import text
from app.database import get_db
from app.schemas.donor import DonorCreate

router = APIRouter(prefix="/donor", tags=["Donor"])

@router.post("/register")
def register_donor(donor: DonorCreate, db=Depends(get_db)):
    query = text("""
        INSERT INTO donors
        (name, email, phone, blood_type, organs, location)
        VALUES
        (:name, :email, :phone, :blood_type, :organs, :location)
    """)

    db.execute(query, {
        "name": donor.name,
        "email": donor.email,
        "phone": donor.phone,
        "blood_type": donor.blood_type,
        "organs": donor.organs,
        "location": donor.location
    })

    db.commit()

    return {"message": "Donor registered successfully"}
