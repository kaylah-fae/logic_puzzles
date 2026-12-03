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

    result = Database.add_subject(user_id, study_mode)
    return jsonify(isError= False,
                    message="Success adding user",
                    statusCode= 200,
                    data=result), 200
    return jsonify(result)

@app.route("/add_survey", methods=["POST"])
@cross_origin()
def add_survey():

    request_data = request.get_json()

    userId = request_data["userId"]
    data = request_data["data"]
    result = Database.add_survey(userId, data)

    return jsonify(result)


@app.route("/add_game_play_instance", methods=["POST"])
@cross_origin()
def add_game_play_instance():

    request_data = request.get_json()

    result = Database.add_game_play_instance(request_data["userId"], request_data["startTime"])

    return jsonify(result)


@app.route("/add_event", methods=["POST"])
@cross_origin()
def add_event():

    request_data = request.get_json()
    gameplay_id = request_data["gameplayId"]
    event = request_data["event"]

    result = Database.add_event(gameplay_id, event)

    return jsonify(result)

if __name__ == "__main__":
    app.run(port=3001)
