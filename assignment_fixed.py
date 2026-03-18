from flask import *
import mysql.connector

app = Flask(__name__)

# Database configuration (fill with your credentials)
db_config = {
    'host': 'localhost',
    'user': 'your_username',
    'password': 'your_password',
    'database': 'your_database_name'
}


def get_db_connection():
    return mysql.connector.connect(**db_config)


def _get_json_request():
    data = request.get_json(silent=True)
    if data is None:
        if request.form:
            return request.form.to_dict()
        return None
    return data


def _validate_fields(data, required):
    return [f for f in required if f not in data]


# ==================== SMARTPHONES ====================

@app.route('/api/smartphones', methods=['POST'])
def insert_smartphone():
    conn = None
    cursor = None
    try:
        data = _get_json_request()
        if not data:
            return jsonify({'error': 'Invalid or missing JSON payload'}), 400

        required = ['name', 'brand', 'model', 'storage', 'ram', 'battery', 'price', 'stock', 'photo']
        missing = _validate_fields(data, required)
        if missing:
            return jsonify({'error': 'Missing fields', 'fields': missing}), 400

        conn = get_db_connection()
        cursor = conn.cursor()

        query = (
            "INSERT INTO smartphones (name, brand, model, storage, ram, battery, price, stock, photo) "
            "VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
        )

        values = (
            data['name'],
            data['brand'],
            data['model'],
            data['storage'],
            data['ram'],
            data['battery'],
            data['price'],
            data['stock'],
            data['photo']
        )

        cursor.execute(query, values)
        conn.commit()

        smartphone_id = cursor.lastrowid
        return jsonify({'message': 'Smartphone inserted successfully', 'id': smartphone_id}), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500

    finally:
        try:
            if cursor:
                cursor.close()
        except Exception:
            pass
        try:
            if conn:
                conn.close()
        except Exception:
            pass


@app.route('/api/smartphones', methods=['GET'])
def get_smartphones():
    conn = None
    cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM smartphones")
        smartphones = cursor.fetchall()
        return jsonify(smartphones), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

    finally:
        try:
            if cursor:
                cursor.close()
        except Exception:
            pass
        try:
            if conn:
                conn.close()
        except Exception:
            pass


# ==================== LAPTOPS ====================

@app.route('/api/laptops', methods=['POST'])
def insert_laptop():
    conn = None
    cursor = None
    try:
        data = _get_json_request()
        if not data:
            return jsonify({'error': 'Invalid or missing JSON payload'}), 400

        required = ['name', 'brand', 'processor', 'ram', 'storage', 'screensize', 'price', 'stock', 'photo']
        missing = _validate_fields(data, required)
        if missing:
            return jsonify({'error': 'Missing fields', 'fields': missing}), 400

        conn = get_db_connection()
        cursor = conn.cursor()

        query = (
            "INSERT INTO laptops (name, brand, processor, ram, storage, screensize, price, stock, photo) "
            "VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
        )

        values = (
            data['name'],
            data['brand'],
            data['processor'],
            data['ram'],
            data['storage'],
            data['screensize'],
            data['price'],
            data['stock'],
            data['photo']
        )

        cursor.execute(query, values)
        conn.commit()

        laptop_id = cursor.lastrowid
        return jsonify({'message': 'Laptop inserted successfully', 'id': laptop_id}), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500

    finally:
        try:
            if cursor:
                cursor.close()
        except Exception:
            pass
        try:
            if conn:
                conn.close()
        except Exception:
            pass


@app.route('/api/laptops', methods=['GET'])
def get_laptops():
    conn = None
    cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM laptops")
        laptops = cursor.fetchall()
        return jsonify(laptops), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

    finally:
        try:
            if cursor:
                cursor.close()
        except Exception:
            pass
        try:
            if conn:
                conn.close()
        except Exception:
            pass


if __name__ == '__main__':
    app.run(debug=True, port=5000)
