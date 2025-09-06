from main import engine, Employee, SessionLocal, Base


def create_sample_employees():
    """Create sample employees for testing"""
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        sample_employees = [
            Employee(
                id="1", 
                name="Иван Петров", 
                email="ivan.petrov@company.com", 
                dept="IT", 
                position="Developer",
                phone_masked="+7 *** *** **01",
                status="active"
            ),
            Employee(
                id="2",
                name="Мария Сидорова", 
                email="maria.sidorova@company.com", 
                dept="HR",
                position="HR Manager", 
                phone_masked="+7 *** *** **02",
                status="active"
            ),
            Employee(
                id="3",
                name="Алексей Иванов", 
                email="alexey.ivanov@company.com", 
                dept="IT",
                position="Senior Developer",
                phone_masked="+7 *** *** **03", 
                status="active"
            ),
            Employee(
                id="4",
                name="Елена Козлова", 
                email="elena.kozlova@company.com", 
                dept="Marketing",
                position="Marketing Manager",
                phone_masked="+7 *** *** **04",
                status="active"
            ),
            Employee(
                id="5",
                name="Дмитрий Смирнов", 
                email="dmitry.smirnov@company.com", 
                dept="Sales",
                position="Sales Manager",
                phone_masked="+7 *** *** **05",
                status="active"
            ),
            Employee(
                id="6",
                name="Анна Морозова", 
                email="anna.morozova@company.com", 
                dept="IT",
                position="QA Engineer",
                phone_masked="+7 *** *** **06",
                status="active"
            ),
            Employee(
                id="7",
                name="Сергей Васильев", 
                email="sergey.vasiliev@company.com", 
                dept="Finance",
                position="Financial Analyst",
                phone_masked="+7 *** *** **07",
                status="active"
            ),
            Employee(
                id="8",
                name="Ольга Николаева", 
                email="olga.nikolaeva@company.com", 
                dept="HR",
                position="HR Specialist",
                phone_masked="+7 *** *** **08",
                status="active"
            ),
        ]
        
        db.add_all(sample_employees)
        db.commit()
        print(f"Created {len(sample_employees)} sample employees")
    finally:
        db.close()


if __name__ == "__main__":
    create_sample_employees()