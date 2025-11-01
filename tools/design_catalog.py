import sqlite3
import json
from datetime import datetime
from typing import Dict, List, Optional
import os

class DesignCatalog:
    """
    Manages storage and retrieval of design projects
    Uses SQLite for lightweight database management
    """
    
    def __init__(self, db_path: str):
        self.db_path = db_path
        # Ensure database directory exists
        db_dir = os.path.dirname(self.db_path)
        if db_dir:
            os.makedirs(db_dir, exist_ok=True)
        self._initialize_database()
    
    def _initialize_database(self):
        """Create database tables if they don't exist"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS designs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    room_type TEXT,
                    style TEXT,
                    budget REAL,
                    design_data TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            conn.commit()
            conn.close()
            print(f"✓ Database initialized at: {self.db_path}")
        except Exception as e:
            print(f"Error initializing database: {e}")
    
    def save_design(self, design_data: Dict) -> int:
        """Save a new design to the catalog"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO designs (title, room_type, style, budget, design_data)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                design_data.get('title', 'Untitled Design'),
                design_data.get('room_type', 'Unknown'),
                design_data.get('style', 'Mixed'),
                design_data.get('budget', 0),
                json.dumps(design_data)
            ))
            
            design_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            return design_id
        except Exception as e:
            print(f"Error saving design: {e}")
            return -1
    
    def get_design(self, design_id: int) -> Optional[Dict]:
        """Retrieve a specific design by ID"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, title, room_type, style, budget, design_data, created_at
                FROM designs WHERE id = ?
            ''', (design_id,))
            
            row = cursor.fetchone()
            conn.close()
            
            if row:
                return {
                    'id': row[0],
                    'title': row[1],
                    'room_type': row[2],
                    'style': row[3],
                    'budget': row[4],
                    'design_data': json.loads(row[5]),
                    'created_at': row[6]
                }
            return None
        except Exception as e:
            print(f"Error getting design: {e}")
            return None
    
    def get_all_designs(self) -> List[Dict]:
        """Retrieve all designs from catalog"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, title, room_type, style, budget, created_at
                FROM designs ORDER BY created_at DESC
            ''')
            
            rows = cursor.fetchall()
            conn.close()
            
            designs = []
            for row in rows:
                designs.append({
                    'id': row[0],
                    'title': row[1],
                    'room_type': row[2],
                    'style': row[3],
                    'budget': row[4],
                    'created_at': row[5]
                })
            
            return designs
        except Exception as e:
            print(f"Error getting all designs: {e}")
            return []
    
    def update_design(self, design_id: int, updates: Dict) -> bool:
        """Update an existing design"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE designs 
                SET title = ?, room_type = ?, style = ?, budget = ?, 
                    design_data = ?, updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
            ''', (
                updates.get('title'),
                updates.get('room_type'),
                updates.get('style'),
                updates.get('budget'),
                json.dumps(updates),
                design_id
            ))
            
            success = cursor.rowcount > 0
            conn.commit()
            conn.close()
            
            return success
        except Exception as e:
            print(f"Error updating design: {e}")
            return False
    
    def delete_design(self, design_id: int) -> bool:
        """Delete a design from catalog"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM designs WHERE id = ?', (design_id,))
            
            success = cursor.rowcount > 0
            conn.commit()
            conn.close()
            
            return success
        except Exception as e:
            print(f"Error deleting design: {e}")
            return False
    
    def search_designs(self, **criteria) -> List[Dict]:
        """Search designs by various criteria"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            query = 'SELECT id, title, room_type, style, budget, created_at FROM designs WHERE 1=1'
            params = []
            
            if 'style' in criteria:
                query += ' AND style = ?'
                params.append(criteria['style'])
            
            if 'room_type' in criteria:
                query += ' AND room_type = ?'
                params.append(criteria['room_type'])
            
            if 'min_budget' in criteria:
                query += ' AND budget >= ?'
                params.append(criteria['min_budget'])
            
            if 'max_budget' in criteria:
                query += ' AND budget <= ?'
                params.append(criteria['max_budget'])
            
            query += ' ORDER BY created_at DESC'
            
            cursor.execute(query, params)
            rows = cursor.fetchall()
            conn.close()
            
            designs = []
            for row in rows:
                designs.append({
                    'id': row[0],
                    'title': row[1],
                    'room_type': row[2],
                    'style': row[3],
                    'budget': row[4],
                    'created_at': row[5]
                })
            
            return designs
        except Exception as e:
            print(f"Error searching designs: {e}")
            return []
