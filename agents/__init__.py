"""
Gruha Alankara - Agents Package
Contains agentic AI orchestrators for interior design
"""

from .interior_agent import InteriorDesignAgent

__all__ = ['InteriorDesignAgent']

__version__ = '1.0.0'

def __init__(self, room_analyzer, style_suggester, 
             furniture_optimizer, budget_planner, design_catalog):
    self.room_analyzer = room_analyzer
    self.style_suggester = style_suggester
    self.furniture_optimizer = furniture_optimizer
    self.budget_planner = budget_planner
    self.design_catalog = design_catalog
    self.image_generator = ImageGenerator()  # ADD THIS
    
    self.memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True
    )
    self.llm = self._initialize_llm()
