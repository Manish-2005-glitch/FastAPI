from pydantic import BaseModel

class Address(BaseModel):
    
    city:str
    state:str
    pin:str


class Patient(BaseModel):
    name:str
    gender:str
    age:int
    address: Address
    
adress_dict = {'city': 'Mumbai', 'state': 'Maharashtra', 'pin': '400001'}
adress1 = Address(**adress_dict)

patient_dict = {'name': 'Amit', 'gender': 'Male', 'age': 30, 'address': adress1}

patient1 = Patient(**patient_dict)
print(patient1)
print(patient1.name)
print(patient1.address.city)
print(patient1.address.state)
print(patient1.address.pin)

temp = patient1.model_dump(include=['name', 'address'], exclude={'address': ['pin']})
print(temp)
print(type(temp))