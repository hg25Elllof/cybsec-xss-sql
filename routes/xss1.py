from flask import Blueprint, request, make_response, redirect, stream_template, render_template
from flask.cli import with_appcontext
from string import Template
from os import getenv

# HOME_PAGE = Template("""<!DOCTYPE HTML> <html> <body> <h1> Home page </h1> <p> Hello, world for real this time! </p> <h3> Comments </h3> 
#                      <form action='/comment' method='post'><input type='text' name='author'></br><textarea name='body'></textarea><input type='submit' value='Submit'></form>
#                      <div> $comments </div> </body> </html>""")

HOME_PAGE = ""

with open("templates/comments.html", "r") as website_html:
    HOME_PAGE = website_html.read()

xss1_blueprint = Blueprint("xss1", __name__, url_prefix="/xss1", cli_group="comments")

class Comment:
    author: str = ""
    body: str = ""
    
    def __init__(self, author: str, body: str):
        self.author = author
        self.body = body

comments: list[Comment] = []

# @xss1_blueprint.cli.command("clear")
# @with_appcontext
# def clear_comments():
#     comments = []

@xss1_blueprint.route("/")
def home():
    comments_html = ""
    for comment in comments:
        comments_html += f"<p><b>{comment.author}</b></p <p>{comment.body}</p>"
    print(__name__)
    # return render_template("website.html", comments = comments_html)
    # return HOME_PAGE.substitute({"comments": comments_html})
    return HOME_PAGE.replace("$comments", comments_html)

@xss1_blueprint.route("/comment", methods=["GET"])
def get_comment():
    print("got the url")
    # return "hello world!"
    # comments_html = ""
    # for comment in comments:
    #     comments_html += f"<p><b>{comment.author}</>b</p <p>{comment.body}</p>"
    return [comment_to_dictify.__dict__ for comment_to_dictify in comments]
    return comments_html
    
@xss1_blueprint.route("/comment", methods=["POST"])
def post_comment():
    print("posted the url") 
    print(request.origin)
    print(request.form)
    
    
    

    comments.append(Comment(request.form["author"], request.form["body"]))
   
    post_response = redirect("/xss1/", 302)
   
    return post_response

@xss1_blueprint.route("/clear", methods=["POST"])
def clear_comments():
    print(request.form["KEY"])
    if request.form["KEY"] == getenv("RESET_KEY"):
        global comments
        comments = []
        return "Success.", 200
    return "No access.", 401