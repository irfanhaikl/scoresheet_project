from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
sports = {
    1: "Ultimate Frisbee",
    2: "Badminton",
    3: "Pickleball",
    4: "Volleyball",
    5: "Basketball",
    6: "5-A-Side",
    7: "Netball",
    8: "Chess",
    9: "Touch Rugby",
    10: "CaptainBall",
    11: "Valorant",
    12: "Mobile Legends"
}

matches = {
    1: [
        {"id": 1, "team_a": "Team A", "team_b": "Team B",
         "score_a": 0, "score_b": 0, "status": "Live"},

        {"id": 2, "team_a": "Team C", "team_b": "Team D",
         "score_a": 0, "score_b": 0, "status": "Upcoming", "time": "15:00"}
    ],

    2: [
        {"id": 3, "team_a": "Team E", "team_b": "Team F",
         "score_a": 11, "score_b": 8, "status": "Live"}
    ]
}


@app.route("/")
def home():
    return render_template("index.html", sports=sports)

@app.route("/admin")
def admin_home():
    return render_template("admin/admin_index.html", sports=sports)

@app.route("/sport/<int:sport_id>")
def sport_page(sport_id):
    sport_name = sports.get(sport_id)
    if not sport_name:
        return "Sport not found", 404

    sport_matches = matches.get(sport_id, [])
    return render_template("sports.html", sport_name=sport_name, matches=sport_matches)

@app.route("/admin/sport/<int:sport_id>")
def admin_sport_page(sport_id):
    sport_name = sports.get(sport_id)
    if not sport_name:
        return "Sport not found", 404

    sport_matches = matches.get(sport_id, [])
    return render_template("admin/admin_sports.html", sport_name=sport_name, matches=sport_matches)

@app.route("/update-score", methods=["POST"])
def update_score():

    data = request.get_json()

    match_id = data.get("match_id")
    team = data.get("team")
    change = data.get("change")

    # Find the match
    for sport_matches in matches.values():
        for match in sport_matches:

            if match["id"] == match_id:

                if team == "a":
                    match["score_a"] += change

                elif team == "b":
                    match["score_b"] += change

                return jsonify({
                    "score_a": match["score_a"],
                    "score_b": match["score_b"]
                })

    return jsonify({"error": "Match not found"}), 404

@app.route("/reset-score", methods=["POST"])
def reset_score():
    data = request.get_json()
    match_id = data.get("match_id")

    for sport_matches in matches.values():
        for match in sport_matches:
            if match["id"] == match_id:
                match["score_a"] = 0
                match["score_b"] = 0
                return jsonify({"score_a": 0, "score_b": 0})

    return jsonify({"error": "Match not found"}), 404

@app.route("/match/<int:match_id>")
def get_match(match_id):
    for sport_matches in matches.values():
        for match in sport_matches:
            if match["id"] == match_id:
                return jsonify(match)
    return jsonify({"error": "Match not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)