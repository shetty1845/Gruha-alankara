import cv2
import numpy as np
from PIL import Image
from typing import Dict, Tuple

class RoomAnalyzer:
    """
    Analyzes room photos to extract dimensions, lighting, and features
    Uses OpenCV for image processing and dimension estimation
    """
    
    def __init__(self):
        self.feature_detector = cv2.ORB_create()
    
    def analyze_room(self, image_path: str) -> Dict:
        """
        Main analysis function for room images
        Extracts dimensions, lighting, colors, and structural features
        """
        image = cv2.imread(image_path)
        if image is None:
            return {'error': 'Could not load image'}
        
        dimensions = self._estimate_dimensions(image)
        lighting = self._analyze_lighting(image)
        colors = self._extract_dominant_colors(image)
        features = self._detect_features(image)
        
        return {
            'dimensions': dimensions,
            'lighting': lighting,
            'dominant_colors': colors,
            'structural_features': features,
            'image_size': image.shape[:2]
        }
    
    def _estimate_dimensions(self, image: np.ndarray) -> Dict:
        """Estimate room dimensions from image"""
        height, width = image.shape[:2]
        
        # Basic dimension estimation (would be more sophisticated with depth sensing)
        estimated_width = round(12 + (width / 100), 1)  # Estimate in feet
        estimated_length = round(15 + (height / 100), 1)
        estimated_height = 9.0  # Standard ceiling height
        
        return {
            'width': estimated_width,
            'length': estimated_length,
            'height': estimated_height,
            'area': round(estimated_width * estimated_length, 2),
            'unit': 'feet'
        }
    
    def _analyze_lighting(self, image: np.ndarray) -> Dict:
        """Analyze lighting conditions in the room"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        avg_brightness = np.mean(gray)
        
        lighting_quality = 'bright' if avg_brightness > 127 else 'moderate' if avg_brightness > 85 else 'dim'
        
        return {
            'average_brightness': int(avg_brightness),
            'quality': lighting_quality,
            'recommendation': self._get_lighting_recommendation(lighting_quality)
        }
    
    def _extract_dominant_colors(self, image: np.ndarray, n_colors: int = 5) -> list:
        """Extract dominant colors from room image"""
        # Reshape image to be a list of pixels
        pixels = image.reshape(-1, 3).astype(np.float32)
        
        # Use k-means clustering to find dominant colors
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 100, 0.2)
        _, labels, centers = cv2.kmeans(pixels, n_colors, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)
        
        # Convert to hex colors
        colors = []
        for center in centers:
            hex_color = '#%02x%02x%02x' % tuple(map(int, center[::-1]))
            colors.append(hex_color)
        
        return colors
    
    def _detect_features(self, image: np.ndarray) -> Dict:
        """Detect structural features like windows, doors, walls"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 50, 150)
        
        # Detect lines (walls, edges)
        lines = cv2.HoughLinesP(edges, 1, np.pi/180, 100, minLineLength=100, maxLineGap=10)
        
        num_lines = len(lines) if lines is not None else 0
        
        return {
            'detected_edges': num_lines,
            'wall_orientation': 'vertical' if num_lines > 20 else 'horizontal',
            'complexity': 'high' if num_lines > 50 else 'moderate' if num_lines > 20 else 'simple'
        }
    
    def _get_lighting_recommendation(self, quality: str) -> str:
        """Get lighting recommendations based on quality"""
        recommendations = {
            'bright': 'Good natural lighting. Consider warm accent lights for evening ambiance.',
            'moderate': 'Add task lighting and ambient fixtures to enhance brightness.',
            'dim': 'Requires multiple light sources. Consider overhead lighting, floor lamps, and wall sconces.'
        }
        return recommendations.get(quality, 'Add appropriate lighting fixtures.')
