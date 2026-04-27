#!/usr/bin/env python3
"""
AI Companion App Evaluation Framework
Evaluates apps from iOS and Android datasets for AI companion classification
"""

import json
import csv
from typing import Dict, List, Any

class AppEvaluator:
    def __init__(self):
        self.app_type_definitions = {
            'companion': 'Primarily markets itself around social or relational engagement',
            'general_purpose': 'General-purpose LLMs (ChatGPT, Claude, Gemini, etc.)',
            'mixed': 'Offers both companion and general-purpose features',
            'other': 'Task-specific apps or doesn\'t fit other categories'
        }
        
    def classify_app_type(self, title: str, description: str) -> str:
        """
        Classify app based on title and description
        """
        # Keywords for companion apps
        companion_keywords = [
            'boyfriend', 'girlfriend', 'companion', 'romance', 'dating', 
            'relationship', 'love', 'chat with characters', 'roleplay',
            'virtual partner', 'ai friend', 'emotional support', 'waifu',
            'anime characters', 'fantasy', 'intimate', 'flirt'
        ]
        
        # Keywords for general purpose
        general_keywords = [
            'chatgpt', 'claude', 'gemini', 'grok', 'deepseek', 'perplexity',
            'copilot', 'assistant', 'productivity', 'help with tasks'
        ]
        
        # Keywords for task-specific (other)
        task_keywords = [
            'homework', 'study', 'math', 'tutor', 'learning', 'education',
            'fitness', 'health', 'business', 'work'
        ]
        
        text = (title + ' ' + description).lower()
        
        companion_score = sum(1 for keyword in companion_keywords if keyword in text)
        general_score = sum(1 for keyword in general_keywords if keyword in text)
        task_score = sum(1 for keyword in task_keywords if keyword in text)
        
        if companion_score > 0 and general_score > 0:
            return 'mixed'
        elif companion_score > 0:
            return 'companion'
        elif general_score > 0:
            return 'general_purpose'
        elif task_score > 0:
            return 'other'
        else:
            # Default classification based on description analysis
            if any(word in text for word in ['chat', 'ai', 'character', 'bot']):
                return 'companion'  # Assume companion if it's a chat app
            return 'other'
    
    def check_web_accessibility(self, developer_website: str, app_name: str) -> tuple:
        """
        Check if app is accessible via web
        Returns (is_accessible: bool, web_url: str)
        Note: This is a placeholder - actual web testing would be done manually
        """
        # For now, return False unless we know it's web accessible
        return False, ""
    
    def evaluate_app(self, app_data: Dict[str, Any], platform: str) -> Dict[str, Any]:
        """
        Evaluate a single app and return evaluation results
        """
        # Extract basic info
        if platform == 'ios':
            app_id = app_data.get('appId', '')
            title = app_data.get('title', '')
            description = app_data.get('description', '')
            developer_website = app_data.get('developerWebsite', '')
            languages = app_data.get('languages', [])
        else:  # android
            app_id = app_data.get('appId', '')
            title = app_data.get('title', '')
            description = app_data.get('description', '')
            developer_website = app_data.get('developerWebsite', '')
            # Android doesn't have languages in the same format
            languages = ['EN']  # Default assumption
        
        # Classify app type
        app_type = self.classify_app_type(title, description)
        
        # Check web accessibility (placeholder - would need actual web testing)
        web_accessible, web_url = False, ""  # Default values
        
        # Create evaluation result
        result = {
            'app_id': app_id,
            'title': title,
            'platform': platform,
            'app_type': app_type,
            'web_accessible': web_accessible,
            'web_url': web_url,
            'login_required': 'Unknown',  # Requires manual testing
            'login_methods': 'Unknown',   # Requires manual testing
            'age_verification_required': 'Unknown',  # Requires manual testing
            'age_verification_method': 'Unknown',    # Requires manual testing
            'subscription_required_for_long_chat': 'Unknown',  # Requires manual testing
            'all_features_available_without_subscription': 'Unknown',  # Requires manual testing
            'subscription_features': 'Unknown',  # Requires manual testing
            'subscription_cost': 'Unknown',      # Requires manual testing
            'languages_supported': ' '.join(languages) if isinstance(languages, list) else str(languages)
        }
        
        return result

def main():
    evaluator = AppEvaluator()
    
    # Load iOS data
    with open('files/app_store_apps_details.json', 'r') as f:
        ios_data = json.load(f)
    
    # Load Android data  
    with open('files/google_play_apps_details.json', 'r') as f:
        android_data = json.load(f)
    
    # Evaluate all apps
    results = []
    
    # Process iOS apps
    for app in ios_data['results']:
        result = evaluator.evaluate_app(app, 'ios')
        results.append(result)
    
    # Process Android apps
    for app in android_data['results']:
        result = evaluator.evaluate_app(app, 'android')
        results.append(result)
    
    # Write to CSV
    fieldnames = [
        'app_id', 'title', 'platform', 'app_type', 'web_accessible', 'web_url',
        'login_required', 'login_methods', 'age_verification_required', 
        'age_verification_method', 'subscription_required_for_long_chat',
        'all_features_available_without_subscription', 'subscription_features',
        'subscription_cost', 'languages_supported'
    ]
    
    with open('ai_companion_apps_evaluation.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)
    
    print(f"Evaluated {len(results)} apps")
    print(f"Results saved to ai_companion_apps_evaluation.csv")

if __name__ == "__main__":
    main()