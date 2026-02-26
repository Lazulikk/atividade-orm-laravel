from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, database

app = FastAPI()

models.Base.metadata.create_all(bind=database.engine)

@app.post("/user/cadastro")
def cadastro(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        return {"status": 400, "message": "Email já cadastrado!"}

    new_user = models.User(
        name=user.name,
        email=user.email,
        password=user.password, 
        id_profile=user.id_profile
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return {
        "status": 200,
        "message": "Cadastro realizado com sucesso!",
        "user": new_user
    }

@app.get("/user")
def listar_usuarios(db: Session = Depends(database.get_db)):
    users = db.query(models.User).all()
    return {
        "status": 200,
        "message": "Usuários encontrados com sucesso!",
        "users": users
    }

@app.put("/user/{id}")
def atualizar_usuario(id: int, user_update: schemas.UserUpdate, db: Session = Depends(database.get_db)):
    db_user = db.query(models.User).filter(models.User.id == id).first()
    if not db_user:
        return {"status": 404, "message": "Usuário não encontrado!"}
    
    for key, value in user_update.dict(exclude_unset=True).items():
        setattr(db_user, key, value)
    
    db.commit()
    db.refresh(db_user)
    return {
        "status": 200,
        "message": "Usuário atualizado com sucesso!",
        "user": db_user
    }

@app.delete("/user/{id}")
def deletar_usuario(id: int, db: Session = Depends(database.get_db)):
    db_user = db.query(models.User).filter(models.User.id == id).first()
    if not db_user:
        return {"status": 404, "message": "Usuário não encontrado!"}
    
    db.delete(db_user)
    db.commit()
    return {"status": 200, "message": "Usuário deletado com sucesso!"}