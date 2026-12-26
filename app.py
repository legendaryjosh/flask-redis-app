
from flask import Flask
from redis import Redis

app = Flask(__name__)
redis = Redis(host='redis', port=6379)

@app.route('/')
def hello():
    redis.incr('hits')
    counter = str(redis.get('hits'), 'utf-8')
    return f"""
    <html>
        <body>
            <h1>Page Visit Counter v2 (running on Kubernetes)</h1>
            <p>This webpage has been viewed <b>{counter}</b> time(s)</p>
            <a href="/reset">Reset Counter</a>
        </body>
    </html>
    """

@app.route('/reset')
def reset():
    redis.set('hits', 0)
    return """
    <html>
        <body>
            <h1>Counter Reset!</h1>
            <p>Counter has been reset to 0</p>
            <a href="/">Go back home</a>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)