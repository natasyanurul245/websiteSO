from flask import Flask, render_template, request, redirect, url_for, jsonify
import mysql.connector
import os

# Tentukan path folder templates secara eksplisit
template_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), 'templates'))
app = Flask(__name__, template_folder=template_dir)

# Koneksi database
def get_db_connection():
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='flask_db', 
    )
    return connection

# Halaman utama
@app.route('/')
def index():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute('SELECT * FROM mahasiswa')
    data = cursor.fetchall()
    connection.close()
    return render_template('index.html', data=data)

# Tambah mahasiswa
@app.route('/add', methods=['GET', 'POST'])
def add_mahasiswa():
    if request.method == 'POST':
        id_mhs = request.form['id']
        nama = request.form['nama']
        jurusan = request.form['jurusan']

        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute('INSERT INTO mahasiswa (id, nama, jurusan) VALUES (%s, %s, %s)', (id_mhs, nama, jurusan))
        connection.commit()
        connection.close()

        return redirect(url_for('index'))
    return render_template('add_mahasiswa.html')

# Edit mahasiswa
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_mahasiswa(id):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute('SELECT * FROM mahasiswa WHERE id = %s', (id,))
    mhs = cursor.fetchone()

    if request.method == 'POST':
        nama = request.form['nama']
        jurusan = request.form['jurusan']
        
        cursor.execute('UPDATE mahasiswa SET nama = %s, jurusans = %s WHERE id = %s', (nama, jurusan, id))
        connection.commit()
        connection.close()
        return redirect(url_for('index'))

    connection.close()
    return render_template('edit_mahasiswa.html', mhs=mhs)

# Hapus mahasiswa
# @app.route('/delete/<int:id>', methods=['GET', 'POST'])
# def delete_mahasiswa(id):
#     connection = get_db_connection
#     cursor = connection.cursor(dictionary=True)
#     cursor.execute('SELECT * FROM mahasiswa WHERE id = %s', (id,))
#     mhs = cursor.fetchone()

#     if request.method == 'POST':
#         cursor.execute('DELETE FROM mahasiswa WHERE id = %s', (id,))
#         connection.commit()
#         connection.close()
#         return redirect(url_for('index'))

#     connection.close()
#     return render_template('delete_mahasiswa.html', mhs=mhs)
# Hapus mahasiswa
# Hapus mahasiswa
@app.route('/delete/<int:id>', methods=['GET', 'POST'])
def delete_mahasiswa(id):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute('SELECT * FROM mahasiswa WHERE id = %s', (id,))
    mhs = cursor.fetchone()

    if request.method == 'POST':
        cursor.execute('DELETE FROM mahasiswa WHERE id = %s', (id,))
        connection.commit()
        connection.close()
        return redirect(url_for('index'))

    connection.close()
    return render_template('delete_mahasiswa.html', mhs=mhs)

# --- API endpoints ---
@app.route('/api/mahasiswa', methods=['GET'])
def api_get_all():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute('SELECT * FROM mahasiswa')
    data = cursor.fetchall()
    connection.close()
    return jsonify(data)

@app.route('/api/mahasiswa/<int:id>', methods=['GET'])
def api_get_by_id(id):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute('SELECT * FROM mahasiswa WHERE id = %s', (id,))
    mhs = cursor.fetchone()
    connection.close()

    if mhs:
        return jsonify(mhs)
    else:
        return jsonify({'message': 'Data tidak ditemukan'}), 404

@app.route('/api/mahasiswa', methods=['POST'])
def api_add():
    data = request.get_json()
    id_mhs = data.get('id')
    nama = data.get('nama')
    jurusan = data.get('jurusan')

    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute('INSERT INTO mahasiswa (id, nama, jurusan) VALUES (%s, %s, %s)', (id_mhs, nama, jurusan))
    connection.commit()
    connection.close()

    return jsonify({'message': 'Data berhasil ditambahkan'}), 201

@app.route('/api/mahasiswa/<int:id>', methods=['PUT'])
def api_update(id):
    data = request.get_json()
    nama = data.get('nama')
    jurusan = data.get('jurusan')

    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute('UPDATE mahasiswa SET nama = %s, jurusan = %s WHERE id = %s', (nama, jurusan, id))
    connection.commit()
    connection.close()

    return jsonify({'message': 'Data berhasil diupdate'})

@app.route('/api/mahasiswa/<int:id>', methods=['DELETE'])
def api_delete(id):
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute('DELETE FROM mahasiswa WHERE id = %s', (id,))
    connection.commit()
    connection.close()

    return jsonify({'message': 'Data berhasil dihapus'})

if __name__ == '__main__':
    app.run(debug=True)