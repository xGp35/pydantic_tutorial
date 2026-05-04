from pydantic import BaseModel, computed_field
from typing import List, Dict, Optional

class Address(BaseModel):
    city : str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    age: int
    gender: str = 'Male'
    address: Address


address_dict = {'city': 'gurgaon', 'state': 'haryana', 'pin': '120025'}

address1 = Address(**address_dict)

patient_dict = {
    'name': 'nitish',
    'age': 30,
    'address': address1
}

patient1 = Patient(**patient_dict)

temp1 = patient1.model_dump()
print(temp1)
print(type(temp1))

temp2 = patient1.model_dump_json()
print(temp2)
print(type(temp2))

temp3 = patient1.model_dump_json(exclude={'address': ['state']})
print(temp3)
print(type(temp3))

temp4 = patient1.model_dump_json(exclude_unset=True)
print(temp4)
print(type(temp4))