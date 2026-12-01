from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models.database import get_db
from app.models.movimentation import Movimentation
from app.schemas.movimentation import MovimentationCreate,MovimentationResponse

router=APIRouter()

# Registro de entrada
@router.post("/input", status_code=status.HTTP_201_CREATED)
def register_input():
    return { 
        "mensagem": "Entrada registrada" 
    }

# Registro de saída
@router.post("/output",status_code=status.HTTP_201_CREATED)
def register_output():
    return { 
        "mensagem": "Saída registrada" 
    }

# Registro de movimentação
@router.post("/movimentation",response_model=MovimentationResponse,status_code=status.HTTP_201_CREATED)
def registration_movimentation(
    movimentation: MovimentationCreate,
    db: Session=Depends(get_db)
):
    new_movimentation=Movimentation(
        product_id=movimentation.product_id,
        user_id=movimentation.user_id,
        type=movimentation.type,
        quantity=movimentation.quantity,
        movimentation_data=movimentation.movimentation_data
    )

    # try/except, validação de movimentação
    try:
        db.add(new_movimentation)
        db.commit()
        db.refresh(new_movimentation)
    except:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Dados inválidos ou movimentação inexistente"
        )

    return new_movimentation

# Busca de movimentações
@router.get("/movimentation",response_model=list[MovimentationResponse])
def list_movimentation(db: Session=Depends(get_db)):
    return db.query(Movimentation).all()
