from typing import Dict, List
import math

class FurnitureOptimizer:
    """
    Optimizes furniture placement for space efficiency and aesthetics
    Considers room dimensions and design style
    """
    
    def __init__(self):
        self.furniture_dimensions = {
            # Furniture type: (width, depth) in feet
            'sofa': (7, 3),
            'loveseat': (5, 3),
            'armchair': (3, 3),
            'coffee table': (4, 2),
            'tv stand': (5, 1.5),
            'dining table': (6, 3),
            'bed_queen': (5, 6.5),
            'bed_king': (6.5, 6.5),
            'nightstand': (2, 1.5),
            'dresser': (5, 2),
            'desk': (4, 2)
        }
    
    def optimize_placement(self, room_dimensions: Dict, style: str) -> Dict:
        """
        Generate optimal furniture placement
        Returns layout suggestions with coordinates
        """
        width = room_dimensions.get('width', 12)
        length = room_dimensions.get('length', 15)
        area = width * length
        
        # Determine room type from area and style
        furniture_list = self._select_furniture(area, style)
        
        # Calculate placement coordinates
        placements = self._calculate_placements(furniture_list, width, length)
        
        # Generate layout tips
        tips = self._generate_layout_tips(area, style)
        
        return {
            'furniture_list': furniture_list,
            'placements': placements,
            'layout_tips': tips,
            'space_utilization': self._calculate_space_usage(furniture_list, area)
        }
    
    def _select_furniture(self, area: float, style: str) -> List[Dict]:
        """Select appropriate furniture based on room size"""
        furniture = []
        
        if area < 120:  # Small room
            furniture = [
                {'type': 'loveseat', 'quantity': 1, 'priority': 'high'},
                {'type': 'armchair', 'quantity': 1, 'priority': 'medium'},
                {'type': 'coffee table', 'quantity': 1, 'priority': 'high'},
                {'type': 'tv stand', 'quantity': 1, 'priority': 'medium'}
            ]
        elif area < 200:  # Medium room
            furniture = [
                {'type': 'sofa', 'quantity': 1, 'priority': 'high'},
                {'type': 'armchair', 'quantity': 2, 'priority': 'medium'},
                {'type': 'coffee table', 'quantity': 1, 'priority': 'high'},
                {'type': 'tv stand', 'quantity': 1, 'priority': 'high'}
            ]
        else:  # Large room
            furniture = [
                {'type': 'sofa', 'quantity': 1, 'priority': 'high'},
                {'type': 'loveseat', 'quantity': 1, 'priority': 'medium'},
                {'type': 'armchair', 'quantity': 2, 'priority': 'medium'},
                {'type': 'coffee table', 'quantity': 1, 'priority': 'high'},
                {'type': 'tv stand', 'quantity': 1, 'priority': 'high'}
            ]
        
        return furniture
    
    def _calculate_placements(self, furniture_list: List[Dict], 
                            width: float, length: float) -> List[Dict]:
        """Calculate optimal x, y coordinates for each furniture piece"""
        placements = []
        
        # Simple placement algorithm (would use more sophisticated layout algorithms in production)
        current_y = 1  # Start 1 foot from wall
        
        for item in furniture_list:
            furniture_type = item['type']
            dims = self.furniture_dimensions.get(furniture_type, (3, 2))
            
            # Center items horizontally
            x_position = (width - dims[0]) / 2
            
            placement = {
                'furniture': furniture_type,
                'quantity': item['quantity'],
                'position': {
                    'x': round(x_position, 1),
                    'y': round(current_y, 1)
                },
                'dimensions': {
                    'width': dims[0],
                    'depth': dims[1]
                },
                'rotation': 0  # degrees
            }
            
            placements.append(placement)
            current_y += dims[1] + 2  # Add spacing
        
        return placements
    
    def _generate_layout_tips(self, area: float, style: str) -> List[str]:
        """Generate style-specific layout tips"""
        tips = [
            f"Maintain at least 2-3 feet of walkway space between furniture pieces",
            f"Position seating to create conversation areas",
            f"Ensure adequate lighting coverage for the {area} sq ft space"
        ]
        
        style_tips = {
            'Modern Minimalist': "Keep furniture minimal and functional with clear sightlines",
            'Scandinavian': "Create cozy nooks with layered textiles and natural light",
            'Industrial': "Balance raw elements with comfortable seating arrangements",
            'Bohemian': "Layer rugs and create relaxed, informal seating clusters",
            'Contemporary': "Use bold focal points and asymmetrical arrangements"
        }
        
        if style in style_tips:
            tips.append(style_tips[style])
        
        return tips
    
    def _calculate_space_usage(self, furniture_list: List[Dict], total_area: float) -> Dict:
        """Calculate how much space is used by furniture"""
        used_area = 0
        
        for item in furniture_list:
            dims = self.furniture_dimensions.get(item['type'], (3, 2))
            used_area += dims[0] * dims[1] * item['quantity']
        
        usage_percent = (used_area / total_area) * 100
        
        return {
            'furniture_area': round(used_area, 2),
            'total_area': round(total_area, 2),
            'usage_percentage': round(usage_percent, 1),
            'status': 'optimal' if 30 <= usage_percent <= 50 else 'crowded' if usage_percent > 50 else 'sparse'
        }
