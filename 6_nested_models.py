from pydantic import BaseModel, computed_field
from typing import List, Dict, Optional

class Address(BaseModel):
    city : str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    age: int
    gender: str
    address: Address


address_dict = {'city': 'gurgaon', 'state': 'haryana', 'pin': '120025'}

address1 = Address(**address_dict)

patient_dict = {
    'name': 'nitish',
    'age': 30,
    'gender': 'Male',
    'address': address1
}

patient1 = Patient(**patient_dict)

print(patient1)
print(patient1.name)
print(patient1.address.city)