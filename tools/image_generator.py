import requests
import base64
from PIL import Image
import io
import os
from typing import Dict

class ImageGenerator:
    """
    Generates interior design images using Stable Diffusion API
    Style-specific image generation based on uploaded room photos
    """
    
    def __init__(self):
        self.api_key = os.getenv('STABLE_DIFFUSION_API_KEY', '')
        self.api_url = "https://stablediffusionapi.com/api/v3/img2img"
        
        # Style-specific prompts
        self.style_prompts = {
            'Modern Minimalist': "modern minimalist interior design, clean lines, neutral colors, minimal furniture, bright natural lighting, contemporary style, photorealistic, 8k, professional photography",
            'Scandinavian': "scandinavian interior design, light wood furniture, white walls, cozy textiles, hygge atmosphere, natural materials, bright and airy, photorealistic, 8k",
            'Industrial': "industrial loft interior, exposed brick walls, metal furniture, concrete floors, edison bulbs, raw materials, urban style, photorealistic, 8k",
            'Bohemian': "bohemian interior design, colorful textiles, layered rugs, plants, eclectic furniture, warm lighting, cozy atmosphere, photorealistic, 8k",
            'Contemporary': "contemporary interior design, bold colors, modern furniture, clean lines, statement pieces, luxury finish, photorealistic, 8k",
            'Traditional': "traditional interior design, classic furniture, rich wood tones, elegant decor, ornate details, warm lighting, photorealistic, 8k",
            'Mid-Century Modern': "mid century modern interior, teak furniture, organic shapes, retro colors, 1960s style, clean lines, photorealistic, 8k",
            'Farmhouse': "farmhouse interior design, rustic wood, white walls, vintage decor, shiplap, cozy atmosphere, country style, photorealistic, 8k"
        }
    
    def generate_design_image(self, image_path: str, style: str, room_type: str) -> Dict:
        """
        Generate AI-styled interior design image from uploaded photo
        """
        print(f"\n🎨 Generating {style} design for {room_type}...")
        
        try:
            # Get style-specific prompt
            prompt = self.style_prompts.get(style, self.style_prompts['Modern Minimalist'])
            prompt = f"{room_type}, {prompt}"
            
            # Read and encode image
            with open(image_path, 'rb') as img_file:
                img_data = base64.b64encode(img_file.read()).decode('utf-8')
            
            # If no API key, return original image with style metadata
            if not self.api_key:
                print("⚠ No API key - using style simulation")
                return self._simulate_style_generation(image_path, style, room_type)
            
            # API request payload
            payload = {
                "key": self.api_key,
                "init_image": img_data,
                "prompt": prompt,
                "negative_prompt": "blurry, low quality, distorted, ugly, bad anatomy, watermark",
                "width": "512",
                "height": "512",
                "samples": "1",
                "num_inference_steps": "30",
                "safety_checker": "yes",
                "enhance_prompt": "yes",
                "guidance_scale": 7.5,
                "strength": 0.7,
                "seed": None
            }
            
            response = requests.post(self.api_url, json=payload, timeout=60)
            
            if response.status_code == 200:
                result = response.json()
                
                if result.get('status') == 'success':
                    print("✓ AI image generated successfully")
                    return {
                        'success': True,
                        'image_url': result.get('output', [None])[0],
                        'style': style,
                        'prompt': prompt
                    }
            
            print(f"⚠ API request failed: {response.status_code}")
            return self._simulate_style_generation(image_path, style, room_type)
            
        except Exception as e:
            print(f"Error generating image: {e}")
            return self._simulate_style_generation(image_path, style, room_type)
    
    def _simulate_style_generation(self, image_path: str, style: str, room_type: str) -> Dict:
        """
        Fallback: Return style metadata without actual AI generation
        """
        return {
            'success': True,
            'image_url': image_path,
            'style': style,
            'room_type': room_type,
            'simulated': True,
            'message': f'{style} style applied (simulation mode - add API key for real AI generation)'
        }
