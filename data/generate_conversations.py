"""
Generate synthetic customer service conversation data
Creates realistic conversations across multiple categories for prototype testing
"""
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

# Conversation templates by category
CONVERSATION_TEMPLATES = {
    "billing": [
        {
            "sentiment": "negative",
            "resolved": False,
            "transcript": "Customer: I was charged ${amount} but my plan should be ${correct_amount}. This is the second month in a row!\nAgent: I apologize for the billing error. Let me investigate this immediately.\nAgent: I see the issue - there was a pricing tier misconfiguration. I'm processing a refund now.\nCustomer: When will I receive it? I need that money back!\nAgent: The refund will process in 3-5 business days. I've also corrected your plan pricing going forward."
        },
        {
            "sentiment": "negative",
            "resolved": True,
            "transcript": "Customer: Why was I charged twice this month? I see two debits for ${amount} each.\nAgent: I'm very sorry about that. Let me check your billing history right away.\nAgent: I can confirm this was a duplicate charge error. I'm issuing an immediate refund for one charge.\nCustomer: Thank you. How long until I see the money back?\nAgent: You should see it within 3-5 business days. I've also added a ${credit} service credit to your account for the inconvenience."
        },
        {
            "sentiment": "neutral",
            "resolved": True,
            "transcript": "Customer: Can you explain the charges on my latest invoice? There are some items I don't recognize.\nAgent: Absolutely! Let me break down your invoice for you.\nAgent: You have your base plan at ${amount}, plus ${addon_cost} for the premium features you activated last month.\nCustomer: Oh right, I forgot I upgraded. That makes sense now.\nAgent: Great! Is there anything else on the invoice that needs clarification?\nCustomer: No, that's clear now. Thank you!"
        }
    ],
    "shipping": [
        {
            "sentiment": "negative",
            "resolved": True,
            "escalated": True,
            "transcript": "Customer: My package was supposed to arrive {days} days ago and tracking still shows 'in transit'! This is unacceptable!\nAgent: I'm very sorry for this delay. Let me track down your package immediately.\nAgent: I see there was a routing error at the distribution center. I'm escalating this to our logistics team now.\nCustomer: I paid extra for express shipping! I need this for an important event!\nAgent: I completely understand. I'm issuing a full shipping refund and upgrading your next order to free overnight shipping. Our logistics manager will call you within the hour with an update."
        },
        {
            "sentiment": "negative",
            "resolved": False,
            "transcript": "Customer: The tracking shows my package was delivered, but I never received it!\nAgent: I'm sorry to hear that. Let me help you locate it.\nAgent: According to the carrier, it was left at the front door at {time}. Did you check with neighbors?\nCustomer: Yes, I've checked everywhere. I think it was stolen!\nAgent: That's very concerning. I'm filing a lost package claim with the carrier and will send a replacement right away.\nCustomer: How long will that take?\nAgent: The replacement will ship within 24 hours with tracking. The carrier investigation can take 5-7 days."
        },
        {
            "sentiment": "positive",
            "resolved": True,
            "transcript": "Customer: Wow, my order arrived two days early! I'm impressed.\nAgent: That's wonderful! We're so glad it arrived quickly.\nCustomer: The packaging was also excellent - everything arrived in perfect condition.\nAgent: Thank you for the feedback! I'll be sure to pass this along to our fulfillment team."
        }
    ],
    "product_quality": [
        {
            "sentiment": "negative",
            "resolved": True,
            "transcript": "Customer: The {product} I received is defective. It {issue} after just {timeframe} of use.\nAgent: I'm sorry the product isn't working properly. That shouldn't happen.\nAgent: I'm sending you a replacement immediately with expedited shipping at no charge.\nCustomer: Do I need to return the defective one first?\nAgent: No, we'll send the replacement right away. I'll email you a prepaid return label for the defective unit.\nCustomer: Great, thanks for the quick resolution!"
        },
        {
            "sentiment": "negative",
            "resolved": False,
            "escalated": True,
            "transcript": "Customer: This is the third defective unit I've received! Each one has had the same {issue} problem.\nAgent: I'm extremely sorry for this recurring issue. This is clearly not acceptable.\nCustomer: I'm about ready to return everything and find a different vendor!\nAgent: I completely understand your frustration. I'm escalating this to our quality control manager right now.\nAgent: They will personally inspect your next replacement before shipping and call you to discuss what's happening.\nCustomer: Fine, but this is my last chance. If it happens again, I'm done."
        }
    ],
    "technical_support": [
        {
            "sentiment": "neutral",
            "resolved": True,
            "transcript": "Customer: I can't get the {feature} to work. I've followed the tutorial but it's not responding.\nAgent: Let me help troubleshoot this. What happens when you try to use the {feature}?\nCustomer: I click the button but nothing happens. No error message either.\nAgent: Try clearing your browser cache and refreshing the page. This often resolves display issues.\nCustomer: Oh that worked! It's loading now. Thank you!\nAgent: Excellent! Let me know if you run into any other issues."
        },
        {
            "sentiment": "negative",
            "resolved": False,
            "escalated": True,
            "transcript": "Customer: The system keeps crashing when I try to {action}. I've lost hours of work!\nAgent: I'm very sorry you're experiencing crashes. This is a serious issue.\nAgent: Can you tell me what happens right before it crashes?\nCustomer: I {action} and then everything freezes. I have to force quit and restart.\nAgent: This needs immediate attention from our engineering team. I'm creating a high-priority ticket and they'll reach out within 2 hours.\nCustomer: I need this fixed today. This is preventing me from doing my job!"
        }
    ],
    "account_access": [
        {
            "sentiment": "neutral",
            "resolved": True,
            "transcript": "Customer: I can't log into my account. I'm entering the right password but it says it's incorrect.\nAgent: Let me help you regain access. I'll send a password reset link to your email.\nCustomer: Okay, I got the email and reset my password. I'm able to log in now!\nAgent: Perfect! For security, I also recommend enabling two-factor authentication in your settings.\nCustomer: Good idea, I'll do that. Thanks!"
        }
    ],
    "feature_request": [
        {
            "sentiment": "positive",
            "resolved": True,
            "transcript": "Customer: I really love your product! Would it be possible to add {feature}? It would make my workflow much better.\nAgent: Thank you for the suggestion! Let me add this to our feature request tracker.\nAgent: I can see this has been requested by other users too. It's currently on our roadmap for Q{quarter}.\nCustomer: That's great to hear! I'll be looking forward to it.\nAgent: I've added your vote to prioritize it. You'll get an email when it's released!"
        }
    ],
    "cancellation": [
        {
            "sentiment": "negative",
            "resolved": True,
            "transcript": "Customer: I want to cancel my subscription. It's too expensive and I'm not using all the features.\nAgent: I'm sorry to hear that. Before canceling, would you be interested in our more affordable plan?\nCustomer: I didn't know there were other options. What's available?\nAgent: We have a basic plan at ${basic_price} that includes the core features. Would that work better for you?\nCustomer: Actually yes! Can you switch me to that instead?\nAgent: Absolutely! I've updated your plan and it will take effect next billing cycle."
        },
        {
            "sentiment": "neutral",
            "resolved": True,
            "transcript": "Customer: I need to cancel my subscription. I'm switching to a competitor that has {feature} we need.\nAgent: I understand. Can I ask what feature specifically you're looking for?\nCustomer: We need {specific_feature} and you don't offer it.\nAgent: Actually, we released that feature last month! It's in the settings under {location}.\nCustomer: Oh I had no idea! Let me check that out before canceling then.\nAgent: Great! I'll hold off on the cancellation. Let me know if you have any questions about the feature."
        }
    ]
}

PRODUCTS = ["widget", "device", "monitor", "keyboard", "headphones", "mouse", "cable", "adapter"]
ISSUES = ["stops working", "makes strange noises", "overheats", "won't turn on", "disconnects randomly"]
FEATURES = ["dark mode", "bulk export", "API access", "mobile app", "offline mode", "advanced reporting"]
ACTIONS = ["export data", "import files", "generate reports", "sync accounts", "process payments"]
TIMEFRAMES = ["a few hours", "one day", "a few days", "a week", "two weeks"]

def generate_conversations(num_conversations=100):
    """Generate synthetic conversations"""
    conversations = []
    start_date = datetime(2026, 1, 1)
    
    # Load existing manual conversations
    script_dir = Path(__file__).parent
    manual_file = script_dir / "data" / "sample_conversations_part1.json"
    
    if manual_file.exists():
        with open(manual_file, 'r') as f:
            conversations = json.load(f)
            print(f"Loaded {len(conversations)} manual conversations")
    
    # Generate additional conversations to reach target
    existing_count = len(conversations)
    categories = list(CONVERSATION_TEMPLATES.keys())
    customer_tiers = ["standard", "premium", "enterprise"]
    
    for i in range(existing_count, num_conversations):
        category = random.choice(categories)
        template = random.choice(CONVERSATION_TEMPLATES[category])
        
        # Generate conversation details
        conv_date = start_date + timedelta(days=random.randint(0, 40))
        
        # Fill in template variables
        transcript = template["transcript"]
        transcript = transcript.replace("{product}", random.choice(PRODUCTS))
        transcript = transcript.replace("{issue}", random.choice(ISSUES))
        transcript = transcript.replace("{feature}", random.choice(FEATURES))
        transcript = transcript.replace("{action}", random.choice(ACTIONS))
        transcript = transcript.replace("{timeframe}", random.choice(TIMEFRAMES))
        transcript = transcript.replace("{amount}", str(random.choice([29, 49, 99, 149, 199])))
        transcript = transcript.replace("{correct_amount}", str(random.choice([29, 49, 99])))
        transcript = transcript.replace("{credit}", str(random.choice([10, 25, 50])))
        transcript = transcript.replace("{addon_cost}", str(random.choice([15, 25, 35])))
        transcript = transcript.replace("{days}", str(random.randint(3, 10)))
        transcript = transcript.replace("{time}", f"{random.randint(9, 17)}:{random.randint(0, 59):02d}")
        transcript = transcript.replace("{basic_price}", str(random.choice([29, 39, 49])))
        transcript = transcript.replace("{specific_feature}", random.choice(FEATURES))
        transcript = transcript.replace("{location}", "Advanced Settings")
        transcript = transcript.replace("{quarter}", str(random.randint(2, 4)))
        
        conversation = {
            "id": f"conv_{i+1:03d}",
            "date": conv_date.isoformat() + "Z",
            "category": category,
            "sentiment": template.get("sentiment", "neutral"),
            "customer_id": f"CUST_{random.randint(1000, 9999)}",
            "customer_tier": random.choice(customer_tiers),
            "issue_resolved": template.get("resolved", random.choice([True, False])),
            "escalated": template.get("escalated", random.choice([True, False]) if template.get("sentiment") == "negative" else False),
            "transcript": transcript
        }
        
        conversations.append(conversation)
    
    return conversations

def save_conversations(conversations, filename="sample_conversations.json"):
    """Save conversations to JSON file"""
    script_dir = Path(__file__).parent
    data_dir = script_dir / "data"
    data_dir.mkdir(exist_ok=True)
    
    filepath = data_dir / filename
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(conversations, f, indent=2, ensure_ascii=False)
    
    print(f"\n✓ Generated {len(conversations)} conversations")
    print(f"✓ Saved to: {filepath}")
    
    # Print statistics
    categories = {}
    sentiments = {}
    for conv in conversations:
        cat = conv['category']
        sent = conv['sentiment']
        categories[cat] = categories.get(cat, 0) + 1
        sentiments[sent] = sentiments.get(sent, 0) + 1
    
    print(f"\nCategory distribution:")
    for cat, count in sorted(categories.items()):
        print(f"  {cat}: {count}")
    
    print(f"\nSentiment distribution:")
    for sent, count in sorted(sentiments.items()):
        print(f"  {sent}: {count}")

if __name__ == "__main__":
    conversations = generate_conversations(120)  # Generate 120 conversations
    save_conversations(conversations)
