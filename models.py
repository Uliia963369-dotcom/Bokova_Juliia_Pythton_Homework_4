# models.py — модели SQLAlchemy , файл описывает какие таблицы должны быть в базе данных
from sqlalchemy import Column, Integer, String, Text, ForeignKey 
from sqlalchemy.orm import relationship, declarative_base 

"""
Column-создает столбцы в таблице базы данных
Integer-тип данных для целых чисел
String-тип данных для короткого текста
Text-тип данных для длинного текста
ForeignKey -связывает одну таблицу с другой

relationship- помогает работать со связными таблицами
declarative_base- позволяет создавать модели таблиц 
"""


Base = declarative_base() 

"""
# Определили модель Post для таблицы "posts" 

"""


class Post(Base): #Создаем модель публикации
 __tablename__ = "posts" #Задаем название таблицы в базе данных
 id = Column(Integer, primary_key=True, index=True) #id уникальный номер публикации
 #primary_key=True означает что id является уникальным идентификатором записи
 title = Column(String(200), nullable=False) # title заголовок
 content = Column(Text, nullable=False) #Текст публикации
 author = Column(String(100), nullable=False) #автор
 views = Column(Integer, default=0) #колличество просмотров 
 likes = Column(Integer, default=0)#колличество отметок нравится  
 
 
 
 comments = relationship("Comment", back_populates="post", cascade="all, delete-orphan") 
 
 
 """
# Определили модель Comment для таблицы "comments" 

"""


class Comment(Base): 
 __tablename__ = "comments" 
 
 id = Column(Integer, primary_key=True, index=True) #id уникальный номер коментария
 #primary_key=True означает что id является уникальным идентификатором записи
 post_id = Column(Integer, ForeignKey("posts.id")) # номер коментария к которой относится комментарий
 content = Column(Text, nullable=False) #Текст коментария
 author = Column(String(100), nullable=False) #автор коментария
  
 post =  relationship("Post", back_populates="comments")
 