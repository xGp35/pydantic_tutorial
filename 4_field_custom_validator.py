from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator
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

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icici.com']

        domain_name = value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    
    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls, val):
        if val > 0 & val < 100:
            return val
        else:
            raise ValueError('Age should be between 0 and 100')
    
    @model_validator(mode='after')
    def validate_emergency_contact(model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return model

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
    'age': '61',
    'email': 'abc@hdfc.com',
    'linkedin_url': 'http://linked/1322', 
    'weight': 75.2,
    # 'married': True,
    # 'allergies': ['pollen', 'dust', 'girls', 'women', 'whale'],
    'contact_details': {'phone': '2352342', 'emergency': '4634512345'}
}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)
#insert_patient_data(patient1)