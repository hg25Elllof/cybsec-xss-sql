from flask import Blueprint, request, make_response, redirect, render_template, url_for
from string import Template
from json import loads, dumps

# HOME_PAGE = Template("""<!DOCTYPE HTML> <html> <body> <h1> Home page </h1> <p> Hello, world for real this time! </p> <h3> Comments </h3> 
#                      <form action='/comment' method='post'><input type='text' name='author'></br><textarea name='body'></textarea><input type='submit' value='Submit'></form>
#                      <div> $comments </div> </body> </html>""")

HOME_PAGE = ""

with open("templates/comments.html", "r") as website_html:
    HOME_PAGE = website_html.read()

xss1_blueprint_private = Blueprint("xss1private", __name__, url_prefix="/xss1-private")

@xss1_blueprint_private.route("/")
def home():
    comments_html = ""

    print(request.cookies.get("comments"))

    if request.cookies.get("comments"):
        for comment in loads(str(request.cookies.get("comments"))):
            comments_html += f"<p><b>{comment['author']}</b></p <p>{comment['body']}</p>"

    return HOME_PAGE.replace("$comments", comments_html)
        
    # return HOME_PAGE.substitute({"comments": comments_html})

# @xss1_blueprint_private.route("/comment", methods=["GET"])
# def get_comment():
#     print("got the url")
#     # return "hello world!"
#     # comments_html = ""
#     # for comment in comments:
#     #     comments_html += f"<p><b>{comment.author}</>b</p <p>{comment.body}</p>"
#     return [comment_to_dictify.__dict__ for comment_to_dictify in comments]
#     return comments_html
    
@xss1_blueprint_private.route("/comment", methods=["POST"])
def post_comment():
    print("posted the url") 
    print(request.origin)
    print(request.form)

    comments = []
    
    if request.cookies.get("comments"):
        comments = loads(str(request.cookies.get("comments")))
        print(comments)
    
    comments.append({"author": request.form["author"], "body": request.form["body"]})

    post_response = redirect("/xss1-private/", 302)
    print(dumps(comments))
    post_response.set_cookie("comments", dumps(comments))

    # comments.append(Comment(request.form["author"], request.form["body"]))
   
    # print("a")
    # print(url_for("xss1private.home"))
   
    return post_response

@xss1_blueprint_private.route("/reset")
def reset_comments():
    # request.cookies.clear()
    reset_response = make_response(render_template("private-reset.html"))
    reset_response.set_cookie("comments", "")
    return reset_response