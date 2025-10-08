from flask import Blueprint, request, jsonify
from src.models.todo import db, Todo

todo_bp = Blueprint('todo', __name__)

@todo_bp.route('/todos/<user_id>', methods=['GET'])
def get_todos(user_id):
    """获取指定用户的所有 TODO"""
    todos = Todo.query.filter_by(user_id=user_id).order_by(Todo.created_at.desc()).all()
    return jsonify([todo.to_dict() for todo in todos])

@todo_bp.route('/todos', methods=['POST'])
def create_todo():
    """创建新的 TODO"""
    data = request.get_json()
    
    if not data or 'user_id' not in data or 'title' not in data:
        return jsonify({'error': 'Missing required fields'}), 400
    
    if not data['title'].strip():
        return jsonify({'error': 'Title cannot be empty'}), 400
    
    todo = Todo(
        user_id=data['user_id'],
        title=data['title'].strip()
    )
    
    db.session.add(todo)
    db.session.commit()
    
    return jsonify(todo.to_dict()), 201

@todo_bp.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """更新 TODO 的完成状态"""
    todo = Todo.query.get_or_404(todo_id)
    data = request.get_json()
    
    if 'completed' in data:
        todo.completed = data['completed']
    
    if 'title' in data and data['title'].strip():
        todo.title = data['title'].strip()
    
    db.session.commit()
    
    return jsonify(todo.to_dict())

@todo_bp.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """删除 TODO"""
    todo = Todo.query.get_or_404(todo_id)
    db.session.delete(todo)
    db.session.commit()
    
    return jsonify({'message': 'Todo deleted successfully'}), 200
