from datetime import datetime
from typing import List, Optional, Dict, Any
import random
import time

from litestar.config.cors import CORSConfig
from sqlalchemy import Boolean, Column, DateTime, Integer, String, Text, BigInteger, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from litestar import Litestar, get, post, Request
from litestar.di import Provide
from litestar.exceptions import NotFoundException
from pydantic import BaseModel
import json

# Database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./random_coffee.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


# Database models
class Employee(Base):
    __tablename__ = "employees"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    dept = Column(String, nullable=False)
    position = Column(String, nullable=False)
    phone_masked = Column(String, nullable=False)
    status = Column(String, nullable=False)
    tenure_months = Column(Integer, default=0)
    has_whatsapp = Column(Boolean, default=True)
    has_telegram = Column(Boolean, default=True)
    email = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class ShuffleHistory(Base):
    __tablename__ = "shuffle_history"

    id = Column(Integer, primary_key=True, index=True)
    groups_json = Column(Text, nullable=False)  # JSON строка с группами
    timestamp = Column(BigInteger, nullable=False)  # Unix timestamp в миллисекундах
    seed = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


# Create tables
Base.metadata.create_all(bind=engine)


# Pydantic models for API
class EmployeeResponse(BaseModel):
    id: str
    name: str
    dept: str
    position: str
    phoneMasked: str
    status: str
    tenureMonths: int
    hasWhatsApp: bool
    hasTelegram: bool
    email: Optional[str] = None

    class Config:
        from_attributes = True


class ShuffleRequest(BaseModel):
    employee_ids: List[str]
    group_size: int


class ShuffleResponse(BaseModel):
    groups: List[List[str]]
    at: int  # timestamp в миллисекундах
    seed: int


class ShuffleHistoryResponse(BaseModel):
    groups: List[List[str]]
    at: int
    seed: int


# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Функция для инициализации базы данных с тестовыми данными
def init_sample_data(db: Session):
    # Проверяем, есть ли уже данные
    if db.query(Employee).first():
        return
    # Создаем тестовых сотрудников
    sample_employees = [
        Employee(id='e1', name='Анна Смирнова', dept='Design', position='Product Designer', phone_masked='+7 (775) *** ** 38', status='Активный', tenure_months=0, has_whatsapp=True,
                 has_telegram=True),
        Employee(id='e2', name='Иван Петров', dept='Backend', position='Go Developer', phone_masked='+7 (775) *** ** 43', status='Активный', tenure_months=0, has_whatsapp=True, has_telegram=True),
        Employee(id='e3', name='Мария Иванова', dept='Frontend', position='React Developer', phone_masked='+7 (870) *** ** 00', status='Приглашение', tenure_months=0, has_whatsapp=True,
                 has_telegram=True, email='use***@example.com'),
        Employee(id='e4', name='Павел Кузнецов', dept='QA', position='QA Engineer', phone_masked='+7 (775) *** ** 38', status='Активный', tenure_months=0, has_whatsapp=True, has_telegram=True),
        Employee(id='e5', name='Ольга Соколова', dept='PM', position='PM', phone_masked='+7 (701) *** ** 96', status='Активный', tenure_months=0, has_whatsapp=True, has_telegram=True),
        Employee(id='e6', name='Сергей Морозов', dept='iOS', position='iOS Dev', phone_masked='+7 (775) *** ** 22', status='Активный', tenure_months=0, has_whatsapp=True, has_telegram=True),
        Employee(id='e7', name='Елена Попова', dept='Android', position='Android Dev', phone_masked='+7 (777) *** ** 47', status='Активный', tenure_months=0, has_whatsapp=True, has_telegram=True),
        Employee(id='e8', name='Дмитрий Волков', dept='DevOps', position='DevOps', phone_masked='+7 (778) *** ** 46', status='Активный', tenure_months=0, has_whatsapp=True, has_telegram=True),
        Employee(id='e9', name='Алексей Фёдоров', dept='Data', position='Data Eng', phone_masked='+7 (701) *** ** 96', status='Активный', tenure_months=0, has_whatsapp=True, has_telegram=True),
        Employee(id='e10', name='Татьяна Козлова', dept='Support', position='Support', phone_masked='+7 (775) *** ** 22', status='Активный', tenure_months=0, has_whatsapp=True, has_telegram=True),
        Employee(id='e11', name='Юрий Орлов', dept='Security', position='Sec Eng', phone_masked='+7 (777) *** ** 47', status='Активный', tenure_months=0, has_whatsapp=True, has_telegram=True),
        Employee(id='e12', name='Наталья Павлова', dept='HR', position='HR', phone_masked='+7 (778) *** ** 46', status='Активный', tenure_months=0, has_whatsapp=True, has_telegram=True),
    ]
    for employee in sample_employees:
        db.add(employee)
    db.commit()


# API endpoints
@get("/")
async def home() -> Dict[str, Any]:
    """Главная страница с описанием API"""
    return {
        "message": "Random Coffee API",
        "endpoints": {
            "GET /employees": "Получить список всех сотрудников",
            "POST /shuffle": "Создать новое перемешивание сотрудников по группам",
            "GET /shuffle/history": "Получить историю всех перемешиваний"
        }
    }


@get("/employees")
async def get_employees(db: Session = Provide(get_db)) -> List[EmployeeResponse]:
    """Получить список всех сотрудников"""
    # Инициализируем тестовые данные если их нет
    init_sample_data(db)

    employees = db.query(Employee).all()
    return [
        EmployeeResponse(
            id=emp.id,
            name=emp.name,
            dept=emp.dept,
            position=emp.position,
            phoneMasked=emp.phone_masked,
            status=emp.status,
            tenureMonths=emp.tenure_months,
            hasWhatsApp=emp.has_whatsapp,
            hasTelegram=emp.has_telegram,
            email=emp.email
        )
        for emp in employees
    ]


@post("/shuffle")
async def create_shuffle(
        request: Request,
        data: ShuffleRequest,
        db: Session = Provide(get_db)
) -> ShuffleResponse:
    """Создать новое перемешивание сотрудников по группам"""

    # Проверяем, что все employee_ids существуют
    existing_employees = db.query(Employee.id).filter(Employee.id.in_(data.employee_ids)).all()
    existing_ids = {emp.id for emp in existing_employees}

    if len(existing_ids) != len(data.employee_ids):
        missing_ids = set(data.employee_ids) - existing_ids
        raise NotFoundException(detail=f"Сотрудники не найдены: {', '.join(missing_ids)}")

    # Создаем копию списка для перемешивания
    shuffled_employees = data.employee_ids.copy()

    # Генерируем seed и перемешиваем
    seed = random.randint(100000000, 999999999)
    random.seed(seed)
    random.shuffle(shuffled_employees)

    # Разбиваем на группы
    groups = []
    for i in range(0, len(shuffled_employees), data.group_size):
        group = shuffled_employees[i:i + data.group_size]
        groups.append(group)

    # Создаем timestamp в миллисекундах
    timestamp = int(time.time() * 1000)

    # Сохраняем в историю
    shuffle_record = ShuffleHistory(
        groups_json=json.dumps(groups),
        timestamp=timestamp,
        seed=seed
    )
    db.add(shuffle_record)
    db.commit()

    return ShuffleResponse(
        groups=groups,
        at=timestamp,
        seed=seed
    )


@get("/shuffle/history")
async def get_shuffle_history(db: Session = Provide(get_db)) -> List[ShuffleHistoryResponse]:
    """Получить историю всех перемешиваний"""

    # Получаем все записи, отсортированные по времени создания (новые первые)
    history_records = db.query(ShuffleHistory).order_by(ShuffleHistory.timestamp.desc()).all()

    return [
        ShuffleHistoryResponse(
            groups=json.loads(record.groups_json),
            at=record.timestamp,
            seed=record.seed
        )
        for record in history_records
    ]


# CORS configuration
cors_config = CORSConfig(
    allow_origins=["*"],  # В продакшене указать конкретные домены
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    allow_credentials=True,
    expose_headers=["*"],
    max_age=86400,  # 24 часа
)

# Create Litestar app
app = Litestar(
    route_handlers=[
        home,
        get_employees,
        create_shuffle,
        get_shuffle_history
    ],
    dependencies={"db": Provide(get_db)},
    cors_config=cors_config,
    debug=True
)

if __name__ == "__main__":
    from granian import Granian

    # Запуск с Granian
    server = Granian(
        "main:app",
        address="127.0.0.1",
        port=8000,
        interface="asgi",
        reload=True
    )
    server.serve()