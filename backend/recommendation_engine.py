"""
Recommendation Engine
Analyzes conversation patterns and generates actionable recommendations using LLM
"""
import os
from typing import List, Dict, Any
from openai import OpenAI
from collections import Counter
import json

class RecommendationEngine:
    """Generates AI-powered recommendations from conversation patterns"""
    
    def __init__(self):
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.llm_model = os.getenv("LLM_MODEL", "gpt-4o-mini")
    
    def analyze_patterns(self, conversations: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Analyze patterns in conversation data
        
        Args:
            conversations: List of conversation objects from semantic search
        
        Returns:
            Dict with detected patterns (categories, sentiments, common themes)
        """
        if not conversations:
            return {
                "category_distribution": {},
                "sentiment_distribution": {},
                "total_conversations": 0,
                "key_themes": []
            }
        
        # Extract metadata
        categories = [c["metadata"].get("category", "unknown") for c in conversations]
        sentiments = [c["metadata"].get("sentiment", "neutral") for c in conversations]
        
        # Count distributions
        category_dist = dict(Counter(categories))
        sentiment_dist = dict(Counter(sentiments))
        
        # Calculate percentages
        total = len(conversations)
        category_pct = {k: round(v/total * 100, 1) for k, v in category_dist.items()}
        sentiment_pct = {k: round(v/total * 100, 1) for k, v in sentiment_dist.items()}
        
        return {
            "category_distribution": category_pct,
            "sentiment_distribution": sentiment_pct,
            "total_conversations": total,
            "escalation_rate": self._calculate_escalation_rate(conversations),
            "resolution_rate": self._calculate_resolution_rate(conversations),
        }
    
    def _calculate_escalation_rate(self, conversations: List[Dict[str, Any]]) -> float:
        """Calculate percentage of escalated conversations"""
        if not conversations:
            return 0.0
        
        escalated = sum(1 for c in conversations if c["metadata"].get("escalated") == "True")
        return round(escalated / len(conversations) * 100, 1)
    
    def _calculate_resolution_rate(self, conversations: List[Dict[str, Any]]) -> float:
        """Calculate percentage of resolved conversations"""
        if not conversations:
            return 0.0
        
        resolved = sum(1 for c in conversations if c["metadata"].get("issue_resolved") == "True")
        return round(resolved / len(conversations) * 100, 1)
    
    def generate_recommendations(
        self, 
        query: str,
        patterns: Dict[str, Any],
        sample_conversations: List[Dict[str, Any]],
        num_recommendations: int = 3
    ) -> List[Dict[str, Any]]:
        """
        Generate actionable recommendations using LLM
        
        Args:
            query: Original user query
            patterns: Analyzed patterns from conversations
            sample_conversations: Sample conversations for context
            num_recommendations: Number of recommendations to generate
        
        Returns:
            List of recommendation dicts with title, description, rationale, impact
        """
        # Prepare sample transcripts (limit to first 3 for token efficiency)
        sample_transcripts = [
            {
                "category": c["metadata"].get("category"),
                "sentiment": c["metadata"].get("sentiment"),
                "excerpt": c["transcript"][:300] + "..."  # First 300 chars
            }
            for c in sample_conversations[:3]
        ]
        
        # Build prompt for LLM
        prompt = f"""You are an AI assistant helping customer service managers take action based on conversation data.

USER QUERY: "{query}"

ANALYSIS RESULTS:
- Total conversations analyzed: {patterns['total_conversations']}
- Category breakdown: {json.dumps(patterns['category_distribution'], indent=2)}
- Sentiment breakdown: {json.dumps(patterns['sentiment_distribution'], indent=2)}
- Escalation rate: {patterns['escalation_rate']}%
- Resolution rate: {patterns['resolution_rate']}%

SAMPLE CONVERSATIONS:
{json.dumps(sample_transcripts, indent=2)}

Based on this data, generate {num_recommendations} specific, actionable recommendations for the customer service team.

For each recommendation, provide:
1. **title**: Short action title (5-10 words)
2. **description**: Clear description of what to do (2-3 sentences)
3. **rationale**: Why this will help based on the data (1-2 sentences)
4. **predicted_impact**: One of [High, Medium, Low]
5. **effort**: One of [Low, Medium, High]
6. **success_likelihood**: Percentage 0-100

Respond with ONLY valid JSON in this format:
{{
  "recommendations": [
    {{
      "title": "...",
      "description": "...",
      "rationale": "...",
      "predicted_impact": "High",
      "effort": "Medium",
      "success_likelihood": 75
    }}
  ]
}}"""

        try:
            # Call OpenAI API
            response = self.openai_client.chat.completions.create(
                model=self.llm_model,
                messages=[
                    {"role": "system", "content": "You are an expert customer service operations analyst. Provide actionable, data-driven recommendations in JSON format."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1500,
                response_format={"type": "json_object"}
            )
            
            # Parse response
            content = response.choices[0].message.content
            result = json.loads(content)
            
            return result.get("recommendations", [])
        
        except Exception as e:
            print(f"Error generating recommendations: {e}")
            # Return fallback recommendations
            return self._generate_fallback_recommendations(patterns)
    
    def _generate_fallback_recommendations(self, patterns: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate simple rule-based recommendations if LLM fails"""
        recommendations = []
        
        # Recommendation based on escalation rate
        if patterns['escalation_rate'] > 15:
            recommendations.append({
                "title": "Reduce Escalation Rate",
                "description": f"Escalation rate is {patterns['escalation_rate']}%, which is above the 15% threshold. Consider additional agent training on conflict resolution.",
                "rationale": "High escalation rates indicate agents may need more support handling complex situations.",
                "predicted_impact": "High",
                "effort": "Medium",
                "success_likelihood": 70
            })
        
        # Recommendation based on top category
        if patterns['category_distribution']:
            top_category = max(patterns['category_distribution'], key=patterns['category_distribution'].get)
            pct = patterns['category_distribution'][top_category]
            
            recommendations.append({
                "title": f"Address {top_category.title()} Issues",
                "description": f"{pct}% of conversations are about {top_category}. Create a focused action plan to address the root causes.",
                "rationale": f"This category represents the majority of customer contacts and offers the highest impact opportunity.",
                "predicted_impact": "High",
                "effort": "Medium",
                "success_likelihood": 65
            })
        
        # Recommendation based on sentiment
        if patterns['sentiment_distribution'].get('negative', 0) > 30:
            recommendations.append({
                "title": "Improve Customer Sentiment",
                "description": f"{patterns['sentiment_distribution']['negative']}% of conversations have negative sentiment. Review quality assurance processes and empathy training.",
                "rationale": "High negative sentiment correlates with customer churn and reduced loyalty.",
                "predicted_impact": "High",
                "effort": "High",
                "success_likelihood": 60
            })
        
        return recommendations[:3]  # Return max 3
    
    def format_response(
        self,
        query: str,
        search_results: List[Dict[str, Any]],
        patterns: Dict[str, Any],
        recommendations: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Format complete response for frontend
        
        Returns:
            Complete response object with insights, recommendations, evidence
        """
        return {
            "query": query,
            "summary": {
                "total_conversations": patterns['total_conversations'],
                "categories": patterns['category_distribution'],
                "sentiments": patterns['sentiment_distribution'],
                "escalation_rate": patterns['escalation_rate'],
                "resolution_rate": patterns['resolution_rate'],
            },
            "recommendations": recommendations,
            "evidence": [
                {
                    "id": result["id"],
                    "excerpt": result["transcript"][:400] + "..." if len(result["transcript"]) > 400 else result["transcript"],
                    "category": result["metadata"].get("category", "unknown"),
                    "sentiment": result["metadata"].get("sentiment", "neutral"),
                    "date": result["metadata"].get("date", ""),
                    "similarity_score": result.get("similarity_score", 0)
                }
                for result in search_results[:5]  # Top 5 evidence snippets
            ],
            "metadata": {
                "timestamp": patterns.get("timestamp", ""),
                "model_used": self.llm_model
            }
        }
