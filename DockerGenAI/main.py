from flask import Flask, request, jsonify, make_response
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from os import environ

import utils.transport
import utils.session
app = Flask(__name__)
CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = environ.get('DATABASE_URL')
db = SQLAlchemy(app)

class User(db.Model):
    __tablename__="users"
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

def json(self):
    return {
        'id':self.id,
        'name':self.name,
        'email':self.email
    }    

db.create_all()

# create a test route
@app.route('/test',methods=['GET'])
def test():
    return jsonify(
        {
            "message":"The server is running"
        }
    )

@app.route('/api/prompt/users', methods=['POST'])
def create_user():
    try:
        data = request.get_json()
        new_user = User(name=data['name'], email=data['email'] )
        db.session.add(new_user)
        db.session.commit()

        return jsonify({
            'id':new_user.id,
            'name':new_user.name,
            'email':new_user.email
        }), 201
    except Exception as e:
        return make_response(jsonify({
            "message":"Something went wrong",
            "error":str(e)
        }),500)
    
# get all the user from the db

@app.route('/api/prompt/users', methods=['GET'])
def get_users():
    try:
        all_users = User.query.all()
        users_data = [
            {
                'id':user.id,
                'name':user.name,
                'email':user.email
            } for user in all_users
        ]
        return jsonify(users_data), 200
    
    except Exception as e:
        return make_response(jsonify(
            {
                "message":'Error Getting Users',
                "error":str(e)
            }
        ), 500)
    
# get the user by their id
@app.route('/api/prompt/users/<id>', methods=['GET'])
def get_user(id):
    try:
        user = User.query.filter_by(id=id).first()
        if user:
            return make_response(jsonify({
                'user':user.json()
            }),200) 
        return make_response(jsonify({
            "message":"user not found"
        }),404)
    except Exception as e:
        return make_response(jsonify({
            "message":"Error getting user by their id",
            "error":str(e)
        }), 500)
    
# update the user by their id

@app.route('/api/prompt/users/<id>', methods=['PUT'])
def update_user(id):
    try:
        user = User.query.filter_by(id=id).first()
        if user:
           data = request.get_json()
           user.name = data['name']
           user.email = data['email']
           db.session.commit()
           return make_response(jsonify({
               'message':'User updated successfully'         
           }), 200)
        return make_response(jsonify({
            "message":"user not found"
        }), 404)
    except Exception as e:
        return make_response(jsonify({
            "message":"Error updating user",
            "error":str(e)
        }), 500)
    
# delete a user by their id
@app.route('/api/prompt/users/<id>',methods=['DELETE'])
def delete_user(id):
    try:
        user = User.query.filter_by(id=id).first()
        if user:
            db.session.delete(user)
            db.session.commit()
            return make_response(jsonify({
                "message":"User deleted"
            }), 200)
        return make_response(jsonify({
            "message":"User Not Found"
        }), 404)
    except Exception as e:
        return make_response(jsonify({
            "message":"Server Error Deleting the User",
            "error":str(e)
        }),500)
    





