from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash 
db=SQLAlchemy()
class Admin(db.Model):
    _tablename_ = 'admins'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    createsd_at = db.Column(db.DateTime, default=datetime.utcnow)
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    def _repr_(self):
        return f"<Admin {self.username}>"
class Item(db.Model):
    _tablename_='items'
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(120),nullable=False)
    description=db.Column(db.Text,nullable=True)
    created_at=db.Column(db.DateTime,default=datetime.utcnow)

    def _repr_(self):
        return f"<Item{self.id}{self.title}>"
class Student(db.Model):
    _tablename_ = 'student'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), unique=True, nullable=False)
    email =db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    createsd_at = db.Column(db.DateTime, default=datetime.utcnow)

    application =db.relationship('application',backref='dtudent',lazy=True)
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
class Application(db.Model):
    _tablename_ = 'application'
    id = db.Column(db.Integer, primary_key=True)
    student_id=db.Column(db.Integer,db.ForeignKey('student.id'),nullable=False)
    resume_filename = db.Column(db.String(120),nullable=False)
    status =db.Column(db.String(50), default='pending')
    createsd_at = db.Column(db.DateTime, default=datetime.utcnow)
    approved_at=db.Column(db.DateTime,nullable=True)

    

