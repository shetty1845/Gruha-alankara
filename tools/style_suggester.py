from typing import List, Dict
import random

class StyleSuggester:
    """
    Suggests interior design styles, color palettes, and decor ideas
    Based on trends and user preferences
    """
    
    def __init__(self):
        self.style_database = {
            'Modern Minimalist': {
                'description': 'Clean lines, neutral colors, and functional furniture with minimal clutter',
                'colors': ['#FFFFFF', '#000000', '#808080', '#F5F5F5'],
                'furniture': ['Low-profile sofa', 'Glass coffee table', 'Geometric shelving', 'Platform bed'],
                'materials': ['Glass', 'Steel', 'Concrete', 'Light wood'],
                'decor': ['Abstract art', 'Minimal sculptures', 'Simple vases', 'Monochrome prints']
            },
            'Scandinavian': {
                'description': 'Bright, airy spaces with natural materials and cozy textiles',
                'colors': ['#FFFFFF', '#F5F5DC', '#87CEEB', '#D2B48C'],
                'furniture': ['Light wood furniture', 'Comfortable armchairs', 'Simple storage', 'Natural fiber rugs'],
                'materials': ['Light wood', 'Cotton', 'Wool', 'Linen'],
                'decor': ['Indoor plants', 'Candles', 'Woven baskets', 'Hygge textiles']
            },
            'Industrial': {
                'description': 'Raw, unfinished look with exposed elements and metal accents',
                'colors': ['#36454F', '#A9A9A9', '#8B4513', '#2F4F4F'],
                'furniture': ['Metal frame furniture', 'Leather seating', 'Reclaimed wood tables', 'Industrial shelving'],
                'materials': ['Metal', 'Brick', 'Concrete', 'Leather'],
                'decor': ['Exposed bulbs', 'Metal art', 'Vintage signs', 'Factory-style lighting']
            },
            'Bohemian': {
                'description': 'Eclectic mix of colors, patterns, and global influences',
                'colors': ['#FF6347', '#FFD700', '#9370DB', '#20B2AA'],
                'furniture': ['Low seating', 'Poufs', 'Rattan furniture', 'Floor cushions'],
                'materials': ['Textiles', 'Rattan', 'Macramé', 'Wood'],
                'decor': ['Layered rugs', 'Wall hangings', 'Plants', 'Patterned pillows', 'Dreamcatchers']
            },
            'Contemporary': {
                'description': 'Current trends with bold accents and sleek furniture',
                'colors': ['#2C3E50', '#ECF0F1', '#E74C3C', '#3498DB'],
                'furniture': ['Sectional sofas', 'Platform beds', 'Floating shelves', 'Modern dining sets'],
                'materials': ['Metal', 'Glass', 'Lacquered wood', 'Polished concrete'],
                'decor': ['Bold artwork', 'Statement lighting', 'Decorative mirrors', 'Accent walls']
            },
            'Traditional': {
                'description': 'Classic elegance with rich woods and timeless pieces',
                'colors': ['#8B4513', '#DAA520', '#800020', '#2F4F4F'],
                'furniture': ['Tufted sofas', 'Wooden cabinets', 'Ornate beds', 'Classic chairs'],
                'materials': ['Dark wood', 'Velvet', 'Silk', 'Marble'],
                'decor': ['Oil paintings', 'Crystal chandeliers', 'Persian rugs', 'Antique pieces']
            },
            'Mid-Century Modern': {
                'description': 'Retro 1950s-60s aesthetic with organic shapes and bold colors',
                'colors': ['#FF6B35', '#004E89', '#F7B801', '#1A535C'],
                'furniture': ['Eames chairs', 'Tapered leg furniture', 'Teak wood pieces', 'Sunburst mirrors'],
                'materials': ['Teak', 'Walnut', 'Plastic', 'Brass'],
                'decor': ['Geometric patterns', 'Starburst clocks', 'Atomic age art', 'Colorful ceramics']
            },
            'Farmhouse': {
                'description': 'Rustic charm with distressed wood and vintage accents',
                'colors': ['#FFFFF0', '#F5F5DC', '#8B4513', '#556B2F'],
                'furniture': ['Farmhouse tables', 'Barn doors', 'Shiplap accent walls', 'Vintage cabinets'],
                'materials': ['Reclaimed wood', 'Metal', 'Cotton', 'Burlap'],
                'decor': ['Mason jars', 'Galvanized metal', 'Vintage signs', 'Rustic wreaths']
            }
        }
    
    def suggest_styles(self, preferences: str) -> Dict:
        """
        Suggest styles based on user preferences
        Returns detailed style information
        """
        # Extract keywords from preferences
        keywords = preferences.lower().split()
        
        matched_styles = []
        for style_name, style_info in self.style_database.items():
            # Check if any keywords match style description
            score = sum(1 for keyword in keywords if keyword in style_info['description'].lower())
            if score > 0 or not keywords:
                matched_styles.append((style_name, style_info, score))
        
        # Sort by score and get top 3
        matched_styles.sort(key=lambda x: x[2], reverse=True)
        
        if not matched_styles:
            # Default to first style if no matches
            default_style = list(self.style_database.items())[0]
            matched_styles = [(default_style[0], default_style[1], 0)]
        
        top_styles = matched_styles[:3]
        
        suggestions = []
        for style_name, style_info, _ in top_styles:
            suggestions.append({
                'name': style_name,
                'description': style_info['description'],
                'color_palette': style_info['colors'],
                'recommended_furniture': style_info['furniture'],
                'materials': style_info['materials'],
                'decor_ideas': style_info['decor']
            })
        
        return {
            'primary_style': suggestions[0] if suggestions else None,
            'alternative_styles': suggestions[1:] if len(suggestions) > 1 else [],
            'total_matches': len(suggestions)
        }
    
    def get_color_scheme(self, style: str) -> List[str]:
        """Get color palette for specific style"""
        return self.style_database.get(style, {}).get('colors', ['#FFFFFF', '#000000'])
    
    def get_decor_recommendations(self, style: str, room_type: str) -> List[str]:
        """Get room-specific decor recommendations"""
        base_decor = self.style_database.get(style, {}).get('decor', [])
        
        # Add room-specific items
        room_specific = {
            'living room': ['Throw pillows', 'Coffee table books', 'Area rug', 'Floor lamp'],
            'bedroom': ['Bedding', 'Nightstand lamps', 'Wall art', 'Curtains'],
            'kitchen': ['Bar stools', 'Pendant lights', 'Open shelving', 'Herb garden'],
            'bathroom': ['Towel sets', 'Storage baskets', 'Mirrors', 'Bath mat'],
            'office': ['Desk lamp', 'Storage boxes', 'Bulletin board', 'Bookshelf']
        }
        
        return base_decor + room_specific.get(room_type.lower(), [])
