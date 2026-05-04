from pydantic import BaseModel, computed_field
from typing import List, Dict, Optional

class Patient(BaseModel):

    name: str
    age: int
    height: float # kg
    weight: float # mt
    married: bool = False
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        value = round(self.weight/(self.height**2),2)
        return value


def insert_patient_data(patient: Patient):

    # Here ideally we should ahve database insertion methods ,but for learnin, we are just printing the values to stdout
    print(patient.name)
    print(patient.age)
    print(patient.married)
    print(patient.allergies)
    print('BMI: ', patient.bmi)
    print('Inserted')

patient_info = {
    'name': 'nitish',
    'age': 30,
    'height': 1.79,
    'weight': 69,
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {'email': 'abc@gmail.com', 'phone': '2352342'}
}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)