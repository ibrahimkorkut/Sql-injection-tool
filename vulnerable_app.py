from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

# Geçici bir veritabanı oluşturup içine bir kullanıcı ekleyelim
def init_db():
    conn = sqlite3.connect(':memory:', check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE users (id INTEGER, username TEXT, password TEXT)')
    cursor.execute('INSERT INTO users VALUES (1, "admin", "cok_gizli_sifre_123")')
    return conn

db_conn = init_db()

# Basit bir giriş sayfası (HTML)
LOGIN_FORM = """
<!DOCTYPE html>
<html>
<head><title>Zafiyetli Giris Paneli</title></head>
<body>
    <h1>LUTFEN GIRIS YAPIN</h1>
    <form method="POST" action="/login">
        Kullanici Adi: <input type="text" name="username"><br>
        Sifre: <input type="password" name="password"><br>
        <input type="submit" value="Giris Yap">
    </form>
    {% if msg %}<p style="color:red">{{ msg }}</p>{% endif %}
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(LOGIN_FORM)

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    # !!! BURASI ZAFIYETLI KISIM !!!
    # Sorguyu guvenli sekilde degil, string birlestirme (format) ile yapiyoruz.
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    print(f"[*] Veritabaninda calistirilan sorgu: {query}")

    cursor = db_conn.cursor()
    try:
        cursor.execute(query)
        user = cursor.fetchone()
        
        if user:
            return "<h1>TEBRIKLER! Basariyla giris yaptiniz. Dashboard sayfasına hoş geldiniz.</h1>"
        else:
            return render_template_string(LOGIN_FORM, msg="Hatali kullanici adi veya sifre!")
    except Exception as e:
        return render_template_string(LOGIN_FORM, msg=f"Veritabani Hatasi: {str(e)}")

if __name__ == '__main__':
    print("[+] Zafiyetli site baslatiliyor: http://127.0.0.1:5000")
    app.run(port=5000)
