# crud.py — функции для работы с БД 
from sqlalchemy.orm import Session #класс который описывает сессию
#чтобы указать с какой сессией будут работать функции
# указывает тип параметра с которой работает функция
from models import Post, Comment #будем обращатся к этим таблицам в базе данных
from fastapi import HTTPException, status #сообщает об ошибке ,
#содержит готовые обозначения HTTP-кодов



#  Реализуй функцию для получения всех постов (ничего не получает и не удаляет)
def get_posts(db: Session, skip: int = 0, limit: int = 100): #сессия для работы с БД, 
   #колличество записей которые нужно пропустить,
   # максимальное колличество записей которые нужно получить
  if skip < 0 :
     raise ValueError("Колличество пропускаемых записей не может быть отрицательным")
  if limit <= 0 :
     raise ValueError("Коллимчество записей должно быть больше нуля")
  
  return db.query(Post).offset(skip).limit(limit).all()#1 обращение к таблицеPost,
#2 пропускает записи,
#3 ограничивает колличество
 
# Реализует функцию для получения одного поста по ID. Если пост не 
#найден, должен вызываться HTTPException 404 
def get_post(db: Session, post_id: int):  #сессия для работы с БД, ID публикации которые мы должны найти
   if post_id <= 0:
      raise HTTPException(
         status_code=status.HTTP_400_BAD_REQUEST,
         detail="ID публикации должен быть положительным числом"
      )
  
  
   post = db.query(Post).filter(Post.id == post_id).first()#1 обращение к таблицеPost,
   #2 обращаемся к таблице публикаций , 3 устанавливаем условия отбора, 4 ищем публикацию у которой 
   #id равен переданому Id, возвращаем первую найденную запись
   
   if post is None :
      raise HTTPException(
         status_code=status.HTTP_404_NOT_FOUND,# код означает не найдено
         detail="Пост не найден"#текст пояснения ошибки
      ) 
   return post   
   
   
   
   
   
#  Функция для получения всех комментариев к конкретному посту 
def get_comments_by_post(db: Session, post_id: int): 
   return db.query(Comment).filter(Comment.post_id == post_id).all()
 #сессия для работы с БД(обращаемся к таблице коментарии
 # ),устанавливаем условия отбора id публикациикоментарии к которой мы 
 # хотим получить,получаем все найденные коментарии 





# Функция для поиска постов. 
def search_posts(db: Session, query: str): # сессия для обращения к базе данных
   #текст который пользователь вводит в строку поиска
   if not query.strip():
      raise HTTPException(
         status_code=status.HTTP_400_BAD_REQUEST,
         detail="Поисковый запрос не может быть пустым"
      )
   
   
   search = f"%{query}%"#% спец символ позволяющий SQL 
   #искать произвольное колличество символов в
    # в любом месте строки
# Используется ilike для регистронезависимого поиска (работает в SQLite)

 
   return db.query(Post).filter((Post.title.ilike(search)) |(Post.content.ilike(search))).all()  
    #ищет слово сначало в заголовке а потом в крментариях
        #обращаемся к столбцу, без учета рагистра букв





# TODO: Функция для получения всех постов конкретного автора 
def get_posts_by_user(db: Session, username: str): #имя автора которого мы хотим получить
    return db.query(Post).filter(Post.author == username).all()
 # обращаемсся к Post, устанавливаем условие,обращаемся к столбцу автора
 #проверяем совпадает ли имя автора с переданым именем
 #получаем все публикации этого \автора
 
 
 
 
 
 #Функция отвечает за создание и сохранение новой публикации в базе данных,
 # добовляет новую публикацию в таблицу
def create_post(db: Session, title: str, content: str, author: str): 
   #сессия заголовок, текст публикации ,автор публикации
   
    if not title.strip() or not content.strip() or not author.strip():
       
         raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Заголовок, текст и автор не должен быть пустым"
         )
      
      
    post = Post(title=title, content=content, author=author)
    db.add(post) #сессия, добовляем обьект в сессию,созданная публикация
    
    try:
       db.commit()
       db.refresh(post)
    except Exception:
       db.rollback()
       raise   
    # подтверждает изменения и сохраняет в базе данных
    # обновляет обьект пост  данными из БД
      
    return post #возвращает новую публикацию
  
  
  
  
  
  #Функция удаляет публиувцию 
def delete_post(db: Session, post_id: int): 
    post = get_post(db, post_id)# функция нвходит существующую публикацию
    db.delete(post)#удоляет(сообщает что нужно удалить)
    
    try:
        db.commit()

    except Exception:
           db.rollback()
           raise   
    # сохраняет изменения
   
    return post
  
  
  
  
      
#Функция добовляет коьентарий к публикации
def add_comment(db: Session, post_id: int, author: str, content: str): 
# Сначала проверим, что пост существует 
 if not author.strip() or not content.strip():
    
      raise HTTPException(
         status_code=status.HTTP_400_BAD_REQUEST,
         detail="Автор и текст коментария не должны быть пустыми"
      )
   
   

 get_post(db, post_id)
     
 comment = Comment(post_id=post_id,  # проверяет что публикация с таким id существует
                       author=author,
                       content=content
                       )
 db.add(comment) #создаем коментарий
 try:
    db.commit()   #сохраняет его в базе
 except Exception:
    db.rollback()
 db.refresh(comment)
    
 return comment 


"""
Этот файл — центральное место для логики БД. 
"""

def add_like(db: Session, post_id: int):
   post = get_post(db, post_id)
   
   post.likes += 1
   
   db.commit()
   db.refresh(post)
   
   return post