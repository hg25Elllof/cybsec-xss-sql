from flask import Blueprint, request, make_response, redirect, render_template, url_for
from string import Template

HOME_PAGE = Template("""<!DOCTYPE HTML> <html> <body> <h1> Home page </h1> <p> Hello, world for real this time! </p> <h3> Comments </h3> 
                     <form action='/comment' method='post'><input type='text' name='author'></br><textarea name='body'></textarea><input type='submit' value='Submit'></form>
                     <div> $comments </div> </body> </html>""")

xss1_blueprint_private = Blueprint("xss1private", __name__, url_prefix="/xss1-private")

class Comment:
    author: str = ""
    body: str = ""
    
    def __init__(self, author: str, body: str):
        self.author = author
        self.body = body

comments: list[Comment] = []

@xss1_blueprint_private.route("/")
def home():
    comments_html = ""
    for comment in comments:
        comments_html += f"<p><b>{comment.author}</b></p <p>{comment.body}</p>"

    return render_template("comments.html")
        
    # return HOME_PAGE.substitute({"comments": comments_html})

@xss1_blueprint_private.route("/comment", methods=["GET"])
def get_comment():
    print("got the url")
    # return "hello world!"
    # comments_html = ""
    # for comment in comments:
    #     comments_html += f"<p><b>{comment.author}</>b</p <p>{comment.body}</p>"
    return [comment_to_dictify.__dict__ for comment_to_dictify in comments]
    return comments_html
    
# @xss1_blueprint_private.route("/comment", methods=["POST"])
# def post_comment():
#     print("posted the url") 
#     print(request.origin)
#     print(request.form)
    
#     comments.append(Comment(request.form["author"], request.form["body"]))
   
#     print("a")
#     print(url_for("xss1private.get_comment"))
   
#     return redirect(url_for('xss1-private.get_comment'), 303)

@xss1_blueprint_private.route("/reset")
def reset_comments():
    return ""