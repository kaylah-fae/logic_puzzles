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
        return (
            jsonify(isError=True, message="Error adding user", statusCode=500),
            500,
        )
    return (
        jsonify(
            isError=False, message="Success adding user", statusCode=200, data=db_id
        ),
        200,
    )


@app.route("/add_survey", methods=["POST"])
@cross_origin()
def add_survey():

    request_data = request.get_json()

    userId = request_data["userId"]
    data = request_data["data"]
    success, db_id = Database.add_survey(userId, data)
    print(db_id)

    if not success:
        return (
            jsonify(isError=True, message="Error adding user", statusCode=500),
            500,
        )
    return (
        jsonify(
            isError=False, message="Success adding user", statusCode=200, data=db_id
        ),
        200,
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
        return (
            jsonify(isError=True, message="Error adding user", statusCode=500),
            500,
        )
    return (
        jsonify(
            isError=False, message="Success adding user", statusCode=200, data=db_id
        ),
        200,
    )


@app.route("/add_event", methods=["POST"])
@cross_origin()
def add_event():

    request_data = request.get_json()
    gameplay_id = request_data["gameplayId"]
    event = request_data["event"]

    success, db_id = Database.add_event(gameplay_id, event)
    print(db_id)
    if not success:
        return (
            jsonify(isError=True, message="Error adding user", statusCode=500),
            500,
        )
    return (
        jsonify(
            isError=False, message="Success adding user", statusCode=200, data=db_id
        ),
        200,
    )


if __name__ == "__main__":
    app.run(port=3001)
