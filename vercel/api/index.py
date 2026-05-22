from flask import Flask, request, jsonify
from docx import Document
import io

app = Flask(__name__)

@app.route('/api/index', methods=['POST'])
def parse_word():
    # 检查是否有文件上传
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files['file']
    
    try:
        # 使用 python-docx 读取二进制文件
        doc = Document(file)
        # 提取所有段落的文本，去掉空白行
        full_text = [para.text.strip() for para in doc.paragraphs if para.text.strip()]
                
        return jsonify({
            "status": "success",
            "text": "\n".join(full_text)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)