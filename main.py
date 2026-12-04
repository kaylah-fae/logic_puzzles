from flask import Flask, render_template, request, url_for, jsonify
from flask_cors import CORS, cross_origin
import Authoring.Database as Database

app = Flask(__name__)


@app.route("/add_subject", methods=["POST"])
@cross_origin()
def add_subject():

    request_data = request.get_json()
    user_id = request_data["userId"]
    study_mode = request_data["studyMode"]

    success, db_id = Database.add_subject(user_id, study_mode)
    print(db_id)
    if not success:
        return jsonify({}, status=500, message="Error adding user")
    return jsonify(
        data={"db_id": str(db_id)}, statusCode=200, message="Success adding user"
    )


@app.route("/add_game_play_instance", methods=["POST"])
@cross_origin()
def add_game_play_instance():

    request_data = request.get_json()

    success, db_id = Database.add_game_play_instance(
        request_data["userId"], request_data["startTime"]
    )
    print(db_id)

    if not success:
        return jsonify({}, status=500, message="Error adding gameplay instance")
    return jsonify(
        data={"db_id": str(db_id)},
        statusCode=200,
        message="Success adding gameplay instance",
    )

@app.route("/add_puzzle", methods=["POST"])
@cross_origin()
def add_puzzle():
    request_data = request.get_json()
    
    success, db_id = Database.add_puzzle(
        request_data
    )
    print(db_id)

    if not success:
        return jsonify({}, status=500, message="Error adding puzzle")
    return jsonify(
        data={"db_id": str(db_id)},
        statusCode=200,
        message="Success adding puzzle",
    )

@app.route("/add_event", methods=["POST"])
@cross_origin()
def add_event():

    request_data = request.get_json()
    user_id = request_data["userId"]
    gameplay_id = request_data["gameplayId"]
    event = request_data["event"]

    success, db_id = Database.add_event(user_id, gameplay_id, event)
    print(db_id)
    if not success:
        return jsonify({}, status=500, message="Error adding event")
    return jsonify(
        data={"db_id": str(db_id)}, statusCode=200, message="Success adding event"
    )


if __name__ == "__main__":
    app.run(port=3001)
