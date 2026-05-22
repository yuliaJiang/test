from flask import Flask, request, jsonify
from docx import Document
import pandas as pd
import io

app = Flask(__name__)

@app.route('/api/index', methods=['POST'])
def parse_file():
    # 1. 检查是否有文件上传
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files['file']
    filename = file.filename.lower()
    
    try:
        # 2. 如果是 Word 文档 (.docx)
        if filename.endswith('.docx'):
            doc = Document(file)
            full_text = [para.text.strip() for para in doc.paragraphs if para.text.strip()]
            return jsonify({
                "status": "success",
                "text": "\n".join(full_text)
            })
            
        # 3. 如果是 Excel 表格 (.xlsx / .xls)
        elif filename.endswith('.xlsx') or filename.endswith('.xls'):
            # 读取 Excel 文件
            df = pd.read_excel(file)
            # 把表格里的缺失值 (NaN) 替换为空字符串，防止大模型误解
            df = df.fillna("")
            # 杀手锏：将表格直接转化为标准的 Markdown 文本格式
            markdown_table = df.to_markdown(index=False)
            
            return jsonify({
                "status": "success",
                "text": markdown_table
            })
            
        # 4. 如果格式不支持
        else:
            return jsonify({"error": "Unsupported file format. Only .docx and .xlsx are allowed."}), 400
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)