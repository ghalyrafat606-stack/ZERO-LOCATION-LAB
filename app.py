
from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ZERO LOCATION LAB</title>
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
    cursor: pointer;
}
#result {
    margin-top: 20px;
    line-height: 1.8;
    overflow-wrap: anywhere;
}
</style>
</head>
<body>
<div class="card">
<h1>ZERO LOCATION LAB</h1>
<h2>位置情報の確認</h2>

<p>
このボタンを押すと、ブラウザが位置情報へのアクセス許可を求めます。
</p>

<p>
許可した場合のみ、現在地の緯度と経度がこの画面に表示されます。
位置情報はサーバーに送信されません。
</p>

<button onclick="getLocation()">
位置情報を許可する
</button>

<div id="result" aria-live="polite"></div>
</div>

<script>
function getLocation() {
    const result = document.getElementById("result");

    if (!navigator.geolocation) {
        result.textContent =
            "お使いのブラウザは位置情報に対応していません。";
        return;
    }

    result.textContent = "位置情報の許可を待っています...";

    navigator.geolocation.getCurrentPosition(
        function(position) {
            result.textContent =
                "位置情報を取得しました。緯度: " +
                position.coords.latitude +
                "、経度: " +
                position.coords.longitude;
        },
        function(error) {
            result.textContent =
                error.code === 1
                ? "位置情報へのアクセスが拒否されました。"
                : "位置情報を取得できませんでした。";
        }
    );
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

