# main.py — приложение FastAPI и маршруты 
# Импорт нужных функций из crud и database 


from fastapi import FastAPI, Request, Depends, Form 
from fastapi.responses import HTMLResponse 
from fastapi.staticfiles import StaticFiles 
from fastapi.templating import Jinja2Templates 
from sqlalchemy.orm import Session 
import crud 
from database import get_db 
import requests 
import uvicorn 


app = FastAPI() 
# Статика и шаблоны 
app.mount("/static", StaticFiles(directory="static"), name="static") 
templates = Jinja2Templates(directory="templates") 


@app.get("/", response_class=HTMLResponse) 
async def read_posts(request: Request, db: Session = Depends(get_db)): 
 posts = crud.get_posts(db) 
 return templates.TemplateResponse(request,
                                   "index.html",
                                   {"posts": posts}
                                   ) 
 
 
@app.get("/posts/{post_id}", response_class=HTMLResponse) 
async def read_post(request: Request, post_id: int, db: Session = Depends(get_db)): 
    post = crud.get_post(db, post_id)
    comments = crud.get_comments_by_post(db, post_id)
 
# Увеличь счетчик просмотров здесь! 
    post.views += 1
    db.commit() 
    db.refresh(post) 
    return templates.TemplateResponse(request,
                                      "post.html",
                                     { "post": post,  "comments": comments}
                                     ) 
 
 
@app.get("/search", response_class=HTMLResponse) 
async def search_posts(
  request: Request,
  s: str, 
  db: Session = Depends(get_db)): 
 results = crud.search_posts(db, s) if s else [] 
 return templates.TemplateResponse(request,
                                   "search.html",
                                  { "posts":results, "query": s}) 



@app.get("/api/posts") 
async def api_get_posts(db: Session = Depends(get_db)): 
   posts = crud.get_posts(db) 
   return [ { 
"id": p.id, 
"title": p.title, 
"author": p.author, 
"content": p.content, 
"views": p.views, 
"likes": p.likes 
} for p in posts 
] 
 



@app.get("/users/{username}", response_class=HTMLResponse)
async def read_user(request: Request, username: str, db: Session = Depends(get_db)):
      posts= crud.get_posts_by_user(db, username)
      return templates.TemplateResponse(request,
        "user.html",
        {"username":username, 
         "posts":posts
         }
        )
      
      
@app.get("/api/posts/{post_id}")
async def api_get_post(
  post_id: int,
  db: Session = 
  Depends(get_db)):
    post = crud.get_post(db, post_id)   
    return {
    "id": post.id,
    "title": post.title,
    "author": post.author,
    "content": post.content,
    "views": post.views,
    "likes": post.likes
    
  }       


@app.get("/posts/create", response_class=HTMLResponse)
async def show_create_post_from(request: Request):
      return templates.TemplateResponse(request,
                                        "create_post.html", {})
       
    
@app.post("/posts/create", response_class=HTMLResponse)
async def create_post(
   request: Request,
   title:str = Form(...),
   content: str = Form(...),
   author: str = Form(...), 
   db: Session = Depends(get_db)): 
# Простая форма создания — опционально для студентов 
  new_post = crud.create_post(db, title=title, content=content, author=author) 
# Перенаправляем на страницу нового поста 
  comments = crud.get_comments_by_post(db, new_post.id)
  return templates.TemplateResponse( request,
                                    "post.html",
                                    {"post": new_post,
                                     "comments": comments}
                                    ) 




@app.post("/posts/{post_id}/comment", response_class=HTMLResponse) 
async def add_comment(request: Request, post_id: int, 
     author: str = Form(...), 
     content: str = Form(...), 
     db: Session = Depends(get_db)): 
  comment = crud.add_comment(db, post_id=post_id, author=author, 
              content=content) 
  post = crud.get_post(db, post_id) 
  comments = crud.get_comments_by_post(db, post_id) 
  
  
  return templates.TemplateResponse(request,
                                    "post.html",
                                    {"post": post, 
                                     "comments": comments}
                                    ) 


 
@app.get("/random_quote", response_class=HTMLResponse) 
async def random_quote(request: Request): 
   try: 
     resp = requests.get("https://api.quotable.io/random", timeout=5) 
     resp.raise_for_status() 
     data = resp.json() 
     quote_text = data.get("content", "Цитата недоступна") 
     quote_author = data.get("author", "Неизвестный") 
   except requests.RequestException: 
    quote_text = "Цитата недоступна" 
    quote_author = "Администрация" 
   return templates.TemplateResponse(request,
                                     "quote.html",
                                     {"quote":quote_text,
                                      "author": quote_author}
                                     ) 



if __name__ == "__main__": 
 
 uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True) 
