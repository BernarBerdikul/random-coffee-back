import asyncio
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import async_session_maker, engine, Base
from app.models import Employee


async def create_sample_employees():
    """Create sample employees for testing"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    async with async_session_maker() as session:
        sample_employees = [
            Employee(name="Иван Петров", email="ivan.petrov@company.com", department="IT"),
            Employee(name="Мария Сидорова", email="maria.sidorova@company.com", department="HR"),
            Employee(name="Алексей Иванов", email="alexey.ivanov@company.com", department="IT"),
            Employee(name="Елена Козлова", email="elena.kozlova@company.com", department="Marketing"),
            Employee(name="Дмитрий Смирнов", email="dmitry.smirnov@company.com", department="Sales"),
            Employee(name="Анна Морозова", email="anna.morozova@company.com", department="IT"),
            Employee(name="Сергей Васильев", email="sergey.vasiliev@company.com", department="Finance"),
            Employee(name="Ольга Николаева", email="olga.nikolaeva@company.com", department="HR"),
        ]
        
        session.add_all(sample_employees)
        await session.commit()
        print(f"Created {len(sample_employees)} sample employees")


if __name__ == "__main__":
    asyncio.run(create_sample_employees())