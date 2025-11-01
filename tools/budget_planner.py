from typing import Dict, List

class BudgetPlanner:
    """
    Creates budget allocation plans for interior design projects
    Suggests cost-effective options matching style and budget
    """
    
    def __init__(self):
        self.budget_categories = [
            'Furniture',
            'Lighting',
            'Decor & Accessories',
            'Paint & Wallpaper',
            'Textiles & Rugs',
            'Installation & Labor'
        ]
        
        self.price_ranges = {
            'budget': {
                'sofa': (300, 800),
                'chair': (100, 300),
                'table': (150, 400),
                'lighting': (50, 200),
                'decor': (20, 100),
                'rug': (100, 300)
            },
            'mid-range': {
                'sofa': (800, 2000),
                'chair': (300, 700),
                'table': (400, 1000),
                'lighting': (200, 500),
                'decor': (100, 300),
                'rug': (300, 800)
            },
            'luxury': {
                'sofa': (2000, 5000),
                'chair': (700, 1500),
                'table': (1000, 3000),
                'lighting': (500, 1500),
                'decor': (300, 1000),
                'rug': (800, 2500)
            }
        }
    
    def create_plan(self, total_budget: float, style: str) -> Dict:
        """
        Create comprehensive budget allocation plan
        """
        # Determine budget tier
        tier = self._determine_budget_tier(total_budget)
        
        # Allocate budget across categories
        allocation = self._allocate_budget(total_budget)
        
        # Generate item recommendations
        recommendations = self._get_recommendations(allocation, tier, style)
        
        # Calculate savings opportunities
        savings_tips = self._generate_savings_tips(tier)
        
        return {
            'total_budget': total_budget,
            'budget_tier': tier,
            'allocation': allocation,
            'recommendations': recommendations,
            'savings_tips': savings_tips,
            'summary': self._create_summary(allocation)
        }
    
    def _determine_budget_tier(self, budget: float) -> str:
        """Determine budget tier based on total amount"""
        if budget < 2000:
            return 'budget'
        elif budget < 5000:
            return 'mid-range'
        else:
            return 'luxury'
    
    def _allocate_budget(self, total_budget: float) -> Dict:
        """Allocate budget across different categories"""
        # Standard percentage allocations
        allocations = {
            'Furniture': 0.45,
            'Lighting': 0.15,
            'Decor & Accessories': 0.15,
            'Paint & Wallpaper': 0.10,
            'Textiles & Rugs': 0.10,
            'Installation & Labor': 0.05
        }
        
        budget_breakdown = {}
        for category, percentage in allocations.items():
            budget_breakdown[category] = {
                'amount': round(total_budget * percentage, 2),
                'percentage': int(percentage * 100)
            }
        
        return budget_breakdown
    
    def _get_recommendations(self, allocation: Dict, tier: str, style: str) -> List[Dict]:
        """Get specific item recommendations with prices"""
        recommendations = []
        
        furniture_budget = allocation['Furniture']['amount']
        lighting_budget = allocation['Lighting']['amount']
        decor_budget = allocation['Decor & Accessories']['amount']
        
        # Furniture recommendations
        price_range = self.price_ranges[tier]
        
        recommendations.append({
            'category': 'Furniture',
            'items': [
                {
                    'item': 'Statement Sofa',
                    'price_range': f"${price_range['sofa'][0]} - ${price_range['sofa'][1]}",
                    'priority': 'High',
                    'style_match': style
                },
                {
                    'item': 'Accent Chairs (2)',
                    'price_range': f"${price_range['chair'][0]*2} - ${price_range['chair'][1]*2}",
                    'priority': 'Medium',
                    'style_match': style
                },
                {
                    'item': 'Coffee Table',
                    'price_range': f"${price_range['table'][0]} - ${price_range['table'][1]}",
                    'priority': 'High',
                    'style_match': style
                }
            ]
        })
        
        # Lighting recommendations
        recommendations.append({
            'category': 'Lighting',
            'items': [
                {
                    'item': 'Overhead Fixture',
                    'price_range': f"${price_range['lighting'][0]} - ${price_range['lighting'][1]}",
                    'priority': 'High',
                    'style_match': style
                },
                {
                    'item': 'Floor Lamp',
                    'price_range': f"${price_range['lighting'][0]//2} - ${price_range['lighting'][1]//2}",
                    'priority': 'Medium',
                    'style_match': style
                }
            ]
        })
        
        # Decor recommendations
        recommendations.append({
            'category': 'Decor & Accessories',
            'items': [
                {
                    'item': 'Wall Art (3 pieces)',
                    'price_range': f"${price_range['decor'][0]*3} - ${price_range['decor'][1]*3}",
                    'priority': 'Medium',
                    'style_match': style
                },
                {
                    'item': 'Throw Pillows & Accessories',
                    'price_range': f"${price_range['decor'][0]*2} - ${price_range['decor'][1]*2}",
                    'priority': 'Low',
                    'style_match': style
                }
            ]
        })
        
        return recommendations
    
    def _generate_savings_tips(self, tier: str) -> List[str]:
        """Generate budget-conscious savings tips"""
        universal_tips = [
            "Shop during seasonal sales for 20-50% discounts",
            "Consider mixing high and low-end pieces for balance",
            "DIY decor items can save 30-40% compared to retail",
            "Buy floor models or gently used furniture for significant savings",
            "Use online marketplaces for vintage and unique finds"
        ]
        
        tier_specific = {
            'budget': [
                "Focus on second-hand stores and online marketplaces",
                "Invest in key pieces and upgrade accessories over time",
                "Paint existing furniture instead of replacing"
            ],
            'mid-range': [
                "Wait for mid-season sales at major retailers",
                "Consider financing options with 0% APR",
                "Invest more in furniture, less in accessories"
            ],
            'luxury': [
                "Work with designers for trade discounts",
                "Invest in timeless pieces that won't need replacement",
                "Consider custom pieces for perfect fit"
            ]
        }
        
        return universal_tips + tier_specific.get(tier, [])
    
    def _create_summary(self, allocation: Dict) -> Dict:
        """Create budget summary"""
        total = sum(cat['amount'] for cat in allocation.values())
        
        return {
            'total_allocated': round(total, 2),
            'largest_category': max(allocation.items(), key=lambda x: x[1]['amount'])[0],
            'number_of_categories': len(allocation)
        }
