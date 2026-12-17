# init_db.py — инициализация базы с тестовыми данными,
# файл чтобы создать таблицы в нашей базе данных и 
#добавить первоначальные тестовые записи
from database import engine, SessionLocal 
from models import Base, Post, Comment 


def init_db():
    Base.metadata.create_all(bind=engine) 
    db = SessionLocal() #создаем сессию
    try: 
        if not db.query(Post).first(): #проверяем есть ли публикации
            post1 = Post( 
                title="Привет, мир!", 
                content="Это первый пост в нашей социальной сети. Здесь немного текста, чтобы можно было увидеть превью.", 
                author="admin", 
                views=10, 
                likes=3 
            ) 
            post2 = Post( 
                title="Второй пост", 
                content="Это второй пост с более интересным содержанием. Добавим немного текста.", 
                author="user123", 
                views=5, 
                likes=1 
            ) 
            db.add_all([post1, post2]) #добавляем две публикации
            db.commit() #сохраняем публикации
# После commit id уже доступны 
            comment1 = Comment( 
                   post_id=post1.id, #получаем id первой публикации два коментария привязаны к первой публикации
                   content="Отличный пост!", 
                   author="user456" 
            ) 
            comment2 = Comment( 
                   post_id=post1.id, 
                   content="Согласен с автором", 
                   author="user789" 
            ) 
            db.add_all([comment1, comment2]) 
            db.commit()# сохраняем коментарии
      
    finally: 
        db.close() #закрываем сессию
        
        
if __name__ == "__main__": 
  init_db() 
print("База данных инициализирована!") 
 

