from fastapi import FastAPI,Depends,Form,File,UploadFile
from sqlmodel import SQLModel,create_engine,Session
from typing import Annotated
from practicemodel import User,Createuser
import os,shutil
url="sqlite:///./users.db"
engine=create_engine(url,echo=True)
SQLModel.metadata.create_all(engine)
app=FastAPI()
def get_session():
   with Session(engine) as session:
      yield session
session_depends=Annotated[Session,Depends(get_session)]
place="uploads"
os.makedirs(place,exist_ok=True)
@app.post("/details")
def login(
   session:session_depends,
   name:str=Form(...),
   phone:int=Form(...),
   email:str=Form(...),
   file:UploadFile=File(...)
   ):
   user_data={"name":name,"phone":phone,"email":email}
   validated=Createuser.model_validate(user_data)
   file_path=os.path.join(place,file.filename)

   with open(file_path,"wb") as F:
      shutil.copyfileobj(file.file, F)
   user=User(**validated.model_dump(),file_path=f"{place}/{file.filename}")
   #    or
#    user=User(
#       name=name,
#       phone=phone,
#       email=email,
#       file_path=file.filename
#  )
   session.add(user)
   session.commit()
   session.refresh(user)
   return user