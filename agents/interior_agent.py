from typing import Dict, Any
from langchain.memory import ConversationBufferMemory
import os

try:
    from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
    HUGGINGFACE_AVAILABLE = True
except ImportError:
    HUGGINGFACE_AVAILABLE = False
    print("Warning: HuggingFace integration not available")

class InteriorDesignAgent:
    """
    AI-powered agentic orchestrator for interior design
    Uses Hugging Face models and image generation for intelligent design
    """
    
    def __init__(self, room_analyzer, style_suggester, 
                 furniture_optimizer, budget_planner, design_catalog):
        self.room_analyzer = room_analyzer
        self.style_suggester = style_suggester
        self.furniture_optimizer = furniture_optimizer
        self.budget_planner = budget_planner
        self.design_catalog = design_catalog
        
        # Import image generator here to avoid circular imports
        try:
            from tools.image_generator import ImageGenerator
            self.image_generator = ImageGenerator()
            print("✓ Image Generator initialized")
        except Exception as e:
            print(f"⚠ Image Generator not available: {e}")
            self.image_generator = None
        
        # Initialize memory
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        
        # Initialize AI model
        self.llm = self._initialize_llm()
    
    def _initialize_llm(self):
        """Initialize Hugging Face LLM for AI-powered suggestions"""
        if not HUGGINGFACE_AVAILABLE:
            return None
        
        try:
            api_key = os.getenv('HUGGINGFACE_API_KEY', '')
            
            if api_key:
                llm = HuggingFaceEndpoint(
                    repo_id="meta-llama/Llama-2-7b-chat-hf",
                    max_new_tokens=512,
                    temperature=0.7,
                    huggingfacehub_api_token=api_key
                )
                chat_model = ChatHuggingFace(llm=llm)
                print("✓ AI Model initialized: Llama-2-7b-chat")
                return chat_model
            else:
                print("⚠ No HuggingFace API key. Using rule-based system.")
                return None
        except Exception as e:
            print(f"Error initializing LLM: {e}")
            return None
    
    def create_design(self, room_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        AI-powered design generation workflow with image styling
        """
        print(f"\n{'='*50}")
        print(f"🤖 Agentic AI Design Generation Started")
        print(f"{'='*50}")
        
        # Step 1: Room Analysis
        print("📸 Step 1: Analyzing room...")
        image_path = room_data.get('image_path')
        room_analysis = self._analyze_room_with_ai(image_path, room_data)
        print(f"✓ Room dimensions: {room_analysis['dimensions']}")
        
        # Step 2: AI-powered style suggestions
        print("\n🎨 Step 2: Generating style suggestions...")
        style_pref = room_data.get('style_preference', '')
        room_type = room_data.get('room_type', 'room')
        
        style_suggestions = self._get_ai_style_suggestions(
            style_pref, 
            room_type, 
            room_analysis
        )
        print(f"✓ Primary style: {style_suggestions['primary_style']['name']}")
        
        # Step 3: Generate AI-styled image (NEW!)
        print("\n🖼️ Step 3: Generating styled design image...")
        styled_image = None
        if image_path and self.image_generator:
            try:
                styled_image = self.image_generator.generate_design_image(
                    image_path, 
                    style_pref, 
                    room_type
                )
                print(f"✓ Styled image generated")
            except Exception as e:
                print(f"⚠ Image generation failed: {e}")
        else:
            print("⚠ No image path or generator available")
        
        # Step 4: Smart furniture optimization
        print("\n🪑 Step 4: Optimizing furniture placement...")
        dimensions = room_data.get('dimensions', room_analysis.get('dimensions'))
        furniture_plan = self.furniture_optimizer.optimize_placement(
            dimensions, 
            style_pref
        )
        print(f"✓ {len(furniture_plan['furniture_list'])} furniture pieces recommended")
        
        # Step 5: Intelligent budget planning
        print("\n💰 Step 5: Creating budget plan...")
        budget = room_data.get('budget', 5000)
        budget_plan = self.budget_planner.create_plan(budget, style_pref)
        print(f"✓ Budget allocated: ${budget_plan['total_budget']}")
        
        # Step 6: Generate AI design description
        print("\n📝 Step 6: Generating AI design narrative...")
        design_narrative = self._generate_design_narrative(
            room_type,
            style_pref,
            budget,
            furniture_plan
        )
        
        # Combine all results
        design_result = {
            'room_analysis': room_analysis,
            'style_suggestions': style_suggestions,
            'styled_image': styled_image,
            'furniture_plan': furniture_plan,
            'budget_plan': budget_plan,
            'ai_narrative': design_narrative,
            'metadata': {
                'room_type': room_type,
                'style': style_pref,
                'total_budget': budget,
                'ai_powered': self.llm is not None
            }
        }
        
        print(f"\n{'='*50}")
        print(f"✅ Design Generation Complete!")
        print(f"{'='*50}\n")
        
        return design_result
    
    def _analyze_room_with_ai(self, image_path, room_data):
        """Enhanced room analysis with AI insights"""
        if image_path:
            try:
                analysis = self.room_analyzer.analyze_room(image_path)
            except Exception as e:
                print(f"⚠ Room analysis error: {e}")
                analysis = self._get_default_analysis(room_data)
        else:
            analysis = self._get_default_analysis(room_data)
        
        return analysis
    
    def _get_default_analysis(self, room_data):
        """Get default room analysis"""
        return {
            'dimensions': room_data.get('dimensions', {
                'width': 12, 'length': 15, 'height': 9, 'unit': 'feet'
            }),
            'lighting': {'quality': 'moderate', 'average_brightness': 120},
            'dominant_colors': ['#FFFFFF', '#808080'],
            'structural_features': {'complexity': 'moderate'}
        }
    
    def _get_ai_style_suggestions(self, style_pref, room_type, room_analysis):
        """AI-enhanced style suggestions"""
        # Get base suggestions
        suggestions = self.style_suggester.suggest_styles(
            f"{style_pref} for {room_type}"
        )
        
        # Enhance with AI if available
        if self.llm:
            try:
                prompt = f"""As an interior design expert, suggest complementary design elements for a {room_type} with {style_pref} style.
                Room dimensions: {room_analysis['dimensions']['width']}x{room_analysis['dimensions']['length']} feet.
                Provide 3 specific design tips."""
                
                response = self.llm.invoke(prompt)
                suggestions['ai_tips'] = str(response.content if hasattr(response, 'content') else response)[:200]
            except Exception as e:
                print(f"AI enhancement failed: {e}")
                suggestions['ai_tips'] = "Focus on creating a cohesive design with balanced proportions."
        
        return suggestions
    
    def _generate_design_narrative(self, room_type, style, budget, furniture_plan):
        """Generate AI narrative describing the design"""
        if self.llm:
            try:
                prompt = f"""Create a brief, elegant description (2-3 sentences) for a {room_type} interior design in {style} style with a ${budget} budget."""
                
                response = self.llm.invoke(prompt)
                return str(response.content if hasattr(response, 'content') else response)[:300]
            except Exception as e:
                print(f"Narrative generation failed: {e}")
        
        # Fallback narrative
        return f"A beautifully curated {room_type} featuring {style} design principles. " \
               f"This space combines {len(furniture_plan['furniture_list'])} carefully selected pieces " \
               f"to create a harmonious and functional environment within a ${budget} budget."
    
    def refine_design(self, design_id: str, feedback: str) -> Dict[str, Any]:
        """AI-powered design refinement based on user feedback"""
        existing_design = self.design_catalog.get_design(design_id)
        
        if self.llm and existing_design:
            try:
                prompt = f"""Based on this feedback: "{feedback}", suggest 3 specific improvements for an interior design."""
                response = self.llm.invoke(prompt)
                existing_design['refinement_suggestions'] = str(response.content if hasattr(response, 'content') else response)
            except Exception as e:
                print(f"Refinement failed: {e}")
        
        return existing_design
