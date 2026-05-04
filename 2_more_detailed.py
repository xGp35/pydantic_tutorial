from pydantic import BaseModel
from typing import List, Dict, Optional

class Patient(BaseModel):

    name: str
    age: int
    weight: float
    married: bool = False
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]

def insert_patient_data(patient: Patient):

    # Here ideally we should ahve database insertion methods ,but for learnin, we are just printing the values to stdout
    print(patient.name)
    print(patient.age)
    print(patient.married)
    print(patient.allergies)
    print('Inserted')

def update_patient_data(patient: Patient):

    # Here ideally we should ahve database insertion methods ,but for learnin, we are just printing the values to stdout
    print(patient.name)
    print(patient.age)
    print('Inserted')

patient_info = {
    'name': 'nitish',
    'age': 30,
    'weight': 75.2,
    # 'married': True,
    # 'allergies': ['pollen', 'dust'],
    'contact_details': {'email': 'abc@gmail.com', 'phone': '2352342'}
}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)
#insert_patient_data(patient1)