from pydantic import BaseModel

class Patient(BaseModel):

    name: str
    age: int

def insert_patient_data(patient: Patient):

    # Here ideally we should ahve database insertion methods ,but for learnin, we are just printing the values to stdout
    print(patient.name)
    print(patient.age)
    print('Inserted')

def update_patient_data(patient: Patient):

    # Here ideally we should ahve database insertion methods ,but for learnin, we are just printing the values to stdout
    print(patient.name)
    print(patient.age)
    print('Inserted')

patient_info = {'name': 'nitish', 'age': 30}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)
insert_patient_data(patient1)