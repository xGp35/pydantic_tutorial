from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: str = Field(max_length=50)
    age: int
    email: EmailStr
    linkedin_url: AnyUrl
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Annotated[bool, Field(default=False, description="Is the patient married or not")]
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length= 5)]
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
    'email': 'abc@gmail.com',
    'linkedin_url': 'http://linked/1322', 
    'weight': 75.2,
    # 'married': True,
    # 'allergies': ['pollen', 'dust', 'girls', 'women', 'whale'],
    'contact_details': {'phone': '2352342'}
}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)
#insert_patient_data(patient1)