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

    success, result = Database.add_subject(user_id, study_mode)
    print(f"DB result: ${result}")
    if not success:
        return jsonify({}, status=500, message="Error adding user")
    return jsonify(
        data=result, statusCode=200, message="Success adding user"
    )


@app.route("/add_game_play_instance", methods=["POST"])
@cross_origin()
def add_game_play_instance():

    request_data = request.get_json()

    success, result = Database.add_game_play_instance(
        request_data["userId"], request_data["pid"], request_data["startTime"]
    )

    print(f"DB result: ${result}")
    if not success:
        return jsonify({}, status=500, message="Error adding gameplay instance")
    return jsonify(
        data=result,
        statusCode=200,
        message="Success adding gameplay instance",
    )

@app.route("/add_puzzle", methods=["POST"])
@cross_origin()
def add_puzzle():
    request_data = request.get_json()
    
    success, result = Database.add_puzzle(
        request_data
    )

    print(f"DB result: ${result}")
    if not success:
        return jsonify({}, status=500, message="Error adding puzzle")
    return jsonify(
        data=result,
        statusCode=200,
        message="Success adding puzzle",
    )

@app.route("/add_event", methods=["POST"])
@cross_origin()
def add_event():

    request_data = request.get_json()
    user_id = request_data["userId"]
    gameplay_id = request_data["gameplayId"]
    time = request_data["time"]
    event = request_data["event"]

    success, result = Database.add_event(user_id, gameplay_id, time, event)
    print(f"DB result: ${result}")
    if not success:
        return jsonify({}, status=500, message="Error adding event")
    return jsonify(
        data=result, statusCode=200, message="Success adding event"
    )


if __name__ == "__main__":
    app.run(port=3001)
