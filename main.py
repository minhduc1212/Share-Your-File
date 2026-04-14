from flask import Flask, render_template, send_from_directory, request
import os
from unidecode import unidecode

def remove_accents(text):
    return unidecode(text)

def search_words(word_list, search_term):
    matching_words = []
    for word in word_list:
        if remove_accents(search_term.lower()) in remove_accents(word.lower()):
            matching_words.append(word)
    return matching_words

app = Flask(__name__)

# Đường dẫn tới thư mục chứa các tệp
UPLOAD_FOLDER = 'F:/USTH Learn/B1/Semester I'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def list_files(directory):
    files = []
    # Duyệt qua tất cả các tệp và thư mục trong thư mục
    for root, _, filenames in os.walk(directory):
        for filename in filenames:
            files.append(os.path.relpath(os.path.join(root, filename), directory))
    return files


@app.route('/')
def index():
    # Lấy danh sách các tệp và thư mục trong thư mục uploads
    files = list_files(app.config['UPLOAD_FOLDER'])
    return render_template('index.html', files=files)

@app.route('/download/<path:filename>')
def download_file(filename):
    # Trả về tệp cho người dùng để tải xuống
    filename = filename.replace('\\', '/')
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True)

@app.route('/search', methods=['POST'])
def search():
    query = request.form['query']
    files = list_files(app.config['UPLOAD_FOLDER'])
    search_results = search_words(files, query)
    return render_template('search_results.html', query=query, search_results=search_results)

if __name__ == '__main__':
    app.run(debug=True, port=1212)
