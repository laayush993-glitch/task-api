import os
from dotenv import load_dotenv
from sqlmodel import Field, Session, SQLModel, create_engine, select

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL, echo=False)

class Task(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    priority: str = "Medium"
    completed: bool = False

def init_db():
    SQLModel.metadata.create_all(engine)

def create_task(title: str, priority: str = "Medium") -> Task:
    with Session(engine) as session:
        task = Task(title=title, priority=priority)
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

def get_all_tasks() -> list[Task]:
    with Session(engine) as session:
        statement = select(Task).order_by(Task.id.desc())
        return list(session.exec(statement).all())

def mark_task_completed(task_id: int) -> Task | None:
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            return None
        task.completed = True
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

def delete_task(task_id: int) -> bool:
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            return False
        session.delete(task)
        session.commit()
        return True
