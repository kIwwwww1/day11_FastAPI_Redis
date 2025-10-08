from sqlalchemy import create_engine, ForeignKey
from sqlalchemy.orm import declarative_base, Mapped, mapped_column, relationship, Session

engine = create_engine('postgresql://postgres:12345@localhost:5432/postgres')
Base = declarative_base()

class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)
    name: Mapped[str] = mapped_column(nullable=False)
    age: Mapped[int]

    articles: Mapped[list['Article']] = relationship(back_populates='user', cascade='all, delete-orphan')

class Article(Base):
    __tablename__ = 'articles'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    title: Mapped[str] = mapped_column(nullable=False)
    content: Mapped[str] = mapped_column(nullable=False)

    user: Mapped['User'] = relationship(back_populates='articles')


Base.metadata.create_all(engine)

data = [
    User(name='Danil', age=18, articles=[Article(title='Hello World', content='Как у вас дела ребяла?'), Article(title='Boooo', content='Тестовое сообщение <3')]),
    User(name='Vika', age=14, articles=[Article(title='Ищу друзей', content='Я играю в валоран и люблю poe2')]),
    User(name='Eva', age=21),
    User(name='Andrey', age=19, articles=[Article(title='Кто ищет друзей', content='Я играю в валоран и люблю програмиирование')])]


def create_test_data():
    with Session(engine) as session:
        session.add_all(data)
        session.commit()
        print('Тестовые данные добавлены')
        
