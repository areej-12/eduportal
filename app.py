from flask import Flask,jsonify,Response
# --from flask_cors import CORS
#CORS(app)
app=Flask(__name__)
courses=[
    {"id":1,"title":"devops engineer","instructor":"memoona amjad "},

    {"id":2,"title":"Softwre deign","instructor":"Adnan Shah "}
]
#now defing 

@app.route('/api/health',methods=['GET'])
def health():
    return jsonify({'status':'ok'}),200

@app.route('/api/courses',methods=['GET'])
def get_stu():
    return jsonify(courses),200
@app.route('/api/courses/<int:id>',methods=['GET'])
def get_stu_id(id):
    data=Response.get_json(courses)
    st_id = next((s for s in  courses if s[id]==id),None)
    if  not st_id:
        return jsonify({'error','no id found'}),404
    return jsonify(courses),200
@app.route('/api/courses',methods=['POST'])
def add_students():
    data = Response.get_json(courses)
    length=len(courses)+1
    new_student={
        "id":length,
        "title":data['title'],
        "instructor":data['instructor']}
    return jsonify(new_student),201
@app.route('/api/courses',methods=['PUT'])
def upadate_id():
    data=Response.get_json(courses)
    return jsonify({'update:','id updated'})
@app.route('/api/courses/id',methods=['DELETE'])
def delete_id(id):
    st_id = next((s for s in courses if s[id]==id),None)
    if not st_id:
        return jsonify({'Error','The id not found'}),404
    return jsonify({'Deleted','The id'},courses),200
if __name__=='__main__':
    app.run(debug=True,port=5000)