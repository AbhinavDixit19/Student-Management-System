from bottle import *
from sqlite3 import *

DB_NAME = "sms.db"


def db_setup():
    con = None
    try:
        con = connect(DB_NAME)
        sql = "create table if not exists student(rno int primary key, name text, marks int)"
        cursor = con.cursor()
        cursor.execute(sql)
        con.commit()
    except Exception as e:
        con.rollback()
    finally:
        if con is not None:
            con.close()


db_setup()

application = Bottle()


@application.route("/", method=["GET", "POST"])
def home():
    con = None
    try:
        con = connect(DB_NAME)
        sql = "select * from student"
        cursor = con.cursor()
        cursor.execute(sql)
        data = cursor.fetchall()
        return template("home", msg=data)
    except Exception as e:
        con.rollback()
        msg = "issue " + str(e)
        return template("home", msg=msg)
    finally:
        if con is not None:
            con.close()


@application.route("/create", method=["GET", "POST"])
def create():
    if request.method == "POST":
        rno = int(request.forms.get("rno"))
        name = request.forms.get("name")
        marks = int(request.forms.get("marks"))
        con = None
        try:
            con = connect(DB_NAME)
            sql = "insert into student values(?, ?, ?)"
            cursor = con.cursor()
            cursor.execute(sql, (rno, name, marks))
            con.commit()
            msg = "record created"
            return template("create", msg=msg)
        except Exception as e:
            con.rollback()
            msg = "issue " + str(e)
            return template("create", msg=msg)
        finally:
            if con is not None:
                con.close()
    else:
        return template("create", msg="")


@application.get("/edit/<r:int>", method=["GET", "POST"])
def edit(r):
    if request.method == "POST":
        rno = int(request.forms.get("rno"))
        name = request.forms.get("name")
        marks = int(request.forms.get("marks"))
        con = None
        try:
            con = connect(DB_NAME)
            sql = "update student set name = ?, marks = ? where rno = ?"
            cursor = con.cursor()
            cursor.execute(sql, (name, marks, rno))
            con.commit()
        except Exception as e:
            con.rollback()
            msg = "issue " + str(e)
            print(msg)
        finally:
            if con is not None:
                con.close()
        redirect("/")
    else:
        con = None
        try:
            con = connect(DB_NAME)
            sql = "select * from student where rno = ?"
            cursor = con.cursor()
            cursor.execute(sql, (r,))
            data = cursor.fetchone()
            return template("edit", msg=data)
        except Exception as e:
            con.rollback()
            msg = "issue " + str(e)
            return template("edit", msg=msg)
        finally:
            if con is not None:
                con.close()


@application.get("/delete/<r:int>", method=["GET", "POST"])
def delete(r):
    if request.method == "POST":
        rno = int(request.forms.get("rno"))
        con = None
        try:
            con = connect(DB_NAME)
            sql = "delete from student where rno = ?"
            cursor = con.cursor()
            cursor.execute(sql, (rno,))
            con.commit()
        except Exception as e:
            con.rollback()
            msg = "issue" + str(e)
            print(msg)
        finally:
            if con is not None:
                con.close()
        redirect("/")
    else:
        con = None
        try:
            con = connect(DB_NAME)
            sql = "select * from student where rno = ?"
            cursor = con.cursor()
            cursor.execute(sql, (r,))
            data = cursor.fetchone()
            return template("delete", msg=data)
        except Exception as e:
            con.rollback()
            msg = "issue" + str(e)
            return template("delete", msg=msg)
        finally:
            if con is not None:
                con.close()


run(application, debug=True, reloader=True, port=4050)
