"""
🎓 计算机专业复试项目：学习笔记管理系统
作者：你的名字
版本：1.0
GitHub：https://github.com/3292993627-cell/interview-project
"""

from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# 模拟数据库 - 存储笔记数据
notes = [
    {"id": 1, "title": "Python基础语法学习", "content": "掌握了变量定义、数据类型、条件判断、循环结构等基础语法。重点理解了列表推导式和函数定义。", "category": "Python", "date": "2024-01-15"},
    {"id": 2, "title": "Flask框架入门实践", "content": "学习Flask路由、模板渲染、请求处理。实现了多页面跳转和数据展示功能。", "category": "Web开发", "date": "2024-01-16"},
    {"id": 3, "title": "Git版本控制掌握", "content": "掌握了git add, commit, push, pull等基本操作。理解了分支管理和协同开发流程。", "category": "开发工具", "date": "2024-01-17"},
    {"id": 4, "title": "复试项目规划", "content": "1. 环境搭建 2. 功能开发 3. 测试优化 4. 部署上线 5. 文档整理", "category": "项目规划", "date": "2024-01-18"}
]

@app.route('/')
def index():
    """首页 - 展示所有笔记"""
    return render_template('index.html', 
                          notes=notes, 
                          total_notes=len(notes),
                          categories=set([note['category'] for note in notes]))

@app.route('/note/<int:note_id>')
def show_note(note_id):
    """显示单条笔记详情"""
    note = next((n for n in notes if n["id"] == note_id), None)
    if note:
        return render_template('note_detail.html', note=note)
    return "笔记不存在", 404

@app.route('/about')
def about():
    """关于页面 - 项目介绍"""
    return render_template('about.html')

@app.route('/api/notes')
def api_notes():
    """API接口 - 返回JSON格式的笔记数据"""
    return jsonify({
        "status": "success",
        "count": len(notes),
        "notes": notes
    })

@app.route('/add', methods=['GET', 'POST'])
def add_note():
    """添加新笔记（模拟功能）"""
    if request.method == 'POST':
        # 获取表单数据
        title = request.form.get('title', '')
        content = request.form.get('content', '')
        category = request.form.get('category', '未分类')
        
        if title and content:
            # 创建新笔记
            new_note = {
                "id": len(notes) + 1,
                "title": title,
                "content": content,
                "category": category,
                "date": "2024-01-19"
            }
            notes.append(new_note)
            return redirect(url_for('index'))
    
    return render_template('add_note.html')

@app.route('/search')
def search_notes():
    """搜索笔记"""
    keyword = request.args.get('q', '')
    if keyword:
        results = [n for n in notes if keyword.lower() in n['title'].lower() or keyword.lower() in n['content'].lower()]
    else:
        results = []
    
    return render_template('search.html', results=results, keyword=keyword)

if __name__ == '__main__':
    print("=" * 70)
    print("🎓 计算机专业复试项目 - 学习笔记管理系统")
    print("=" * 70)
    print("📁 项目路径:", "C:\\Users\\32929\\Desktop\\interview-project")
    print("🌐 本地访问: http://localhost:5000")
    print("📊 数据统计: {} 条笔记，{} 个分类".format(len(notes), len(set([n['category'] for n in notes]))))
    print("\n🔗 可用页面:")
    print("  1. 首页              - http://localhost:5000")
    print("  2. 添加笔记          - http://localhost:5000/add")
    print("  3. 搜索功能          - http://localhost:5000/search?q=Python")
    print("  4. 关于页面          - http://localhost:5000/about")
    print("  5. API接口           - http://localhost:5000/api/notes")
    print("  6. 笔记详情          - http://localhost:5000/note/1")
    print("\n🚀 按 Ctrl+C 停止服务器")
    print("=" * 70)
    app.run(debug=True, port=5000)