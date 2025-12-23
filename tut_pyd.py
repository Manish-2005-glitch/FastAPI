from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated

#schema
class Patient(BaseModel):
    
    name:Annotated[str, Field(max_length=50, title = "Full Name of the patient", description="Name should not contain numbers or special characters", examples = ['Nitish', 'Amit'])]
    email: EmailStr
    linkedin_url: AnyUrl
    age:int = Field(..., gt=0, lt=80)
    height: float
    weight:Annotated[float, Field(gt=0, strict=True, description="Weight in kilograms")]
    married:bool
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]
    
    @computed_field
    @property
    def calculate_bmi(self) -> float:
        bmi = round(self.weight / (self.height ** 2),2)
        return bmi
    
    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Emergency contact is required for patients above 60 years of age')
        return model
    
    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icici.com']
        domain_name = value.split('@')[-1]
        
        if domain_name not in valid_domains:
            raise ValueError('Not a valid email domain')
        return value
    
    @field_validator('name')
    @classmethod
    def name_validator(cls,value):
        return value.upper()

def insert_patient_data(patient : Patient):
    
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.email)
    print(patient.linkedin_url)
    print('BMI', patient.calculate_bmi)
    print('inserted')

def Update_patient_data(patient : Patient):
    
    print(patient.name)
    print(patient.age)
    print('updated')
    
patient_info = {'name': 'Nitish', 'age': 70,'height': '1.75', 'weight': 75.5,'linkedin_url': "https://linkedin.com/in/nitish", 'email':'abc@icici.com', 'married': True,  'contact_details': {'phone': '123-456-7890', 'emergency': '987-654-3210'}, 'allergies': ['pollen', 'nuts']}

#Object creation
Patient1 = Patient(**patient_info) #Unpacking dictionary to match the fields of Patient class

insert_patient_data(Patient1)
Update_patient_data(Patient1)