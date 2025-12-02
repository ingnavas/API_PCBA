
# Deve ser chamado pelo prompt de comando como 
# uvicorn app.main:app --reload





from fastapi import FastAPI
from app.routes import dispositivo, tipo_dispositivo, tipo_identificador, tipo_etapa, tipo_firmware, firmware, produto
from app.database import engine, Base




app = FastAPI(title="API Dispositivos")

# para crias as  tabelas automaticamente usando "Base.metadata.create_all(bind=engine)"" Esta criação de tabelas é só par recriar do zero.
# Aplica se não tem migrations e se pode apagar as tabelas. Para usar descomente uma vez a linha a seguir depois de apagar tabelas no banco
Base.metadata.create_all(bind=engine)


app.include_router(tipo_dispositivo.router, prefix="/tipos-dispositivos", tags=["Tipos de Dispositivos"])
app.include_router(tipo_identificador.router, prefix="/tipos-identificadores", tags=["Tipos de Identificadores"])
app.include_router(dispositivo.router, prefix="/dispositivos", tags=["Dispositivos"])
app.include_router(tipo_firmware.router, prefix="/tipos-firmware", tags=["Tipos de Firmware"])
app.include_router(tipo_etapa.router, prefix="/tipos-etapas", tags=["Tipos de Etapas"])
app.include_router(firmware.router, prefix="/firmwares", tags=["Firmwares"])
app.include_router(produto.router, prefix="/produtos", tags=["Produtos"])


