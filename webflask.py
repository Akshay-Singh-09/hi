from flask import Flask, render_template

web= Flask(__name__)
@web.route("/",methods = ["GET","POST"])
def home():
    return render_template("home.html")
@web.route("/about",methods = ["GET","POST"])
def about():
    return render_template("about.html")
@web.route("/contact",methods = ["GET","POST"])
def contact():
    return render_template("contact.html")
if __name__ == "__main__":
    web.run(debug=True)
    
    #http://127.0.0.1:5000/