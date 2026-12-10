from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ZERO セキュリティラボ</title>
<style>
body {
    background: #101827;
    color: white;
    font-family: sans-serif;
    text-align: center;
    padding: 30px 15px;
}
.card {
    background: #1d2b40;
    padding: 25px;
    border-radius: 15px;
    max-width: 450px;
    margin: auto;
}
button {
    background: #16a36a;
    color: white;
    border: none;
    padding: 14px 22px;
    border-radius: 9px;
    font-size: 16px;
}
</style>
</head>
<body>
<div class="card">
<h1>ZERO セキュリティラボ</h1>
<h2>位置情報プライバシー教育</h2>
<p>このページは位置情報の仕組みを学ぶためのデモです。</p>
<p>位置情報を取得したり送信したりすることはありません。</p>
<p>不審なリンクや位置情報の許可要求には注意してください。</p>
<button onclick="alert('位置情報は取得されていません。')">
確認する
</button>
</div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
