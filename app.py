from flask import Flask,jsonify,request
import ipl
app = Flask(__name__)

@app.route('/')
def hello_world():  # put application's code here
    return 'Hello World!'

@app.route('/api/teams')
def team_api():
    teams = ipl.teamsAPI()
    return jsonify(teams)

@app.route('/api/teamvteam')
def teamvteam():

    team1 = request.args.get('team1')
    team2 = request.args.get('team2')

    response = ipl.teamVteamAPI(team1, team2)

    print(response)

    return jsonify(response)

app.run(debug=True)

if __name__ == '__main__':
    app.run()
