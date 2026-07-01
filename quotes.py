import random

quotes = [

    "🌟 Small progress every day leads to big success.",

    "💪 Believe in yourself. You are stronger than you think.",

    "📚 Consistency is the key to success.",

    "🚀 Success doesn't come from what you do occasionally; it comes from what you do consistently.",

    "✨ Dream big, work hard and stay focused.",

    "🏆 Every expert was once a beginner.",

    "🌱 Keep learning because knowledge is your superpower.",

    "🔥 One chapter today is one step closer to your dream.",

    "💯 Hard work beats talent when talent doesn't work hard.",

    "🎯 Stay positive, stay focused, and never stop learning.",

    "📖 Success is the sum of small efforts repeated every day.",

    "🌈 Believe in the process. Every study session counts.",

    "⭐ The future belongs to those who prepare today.",

    "🚀 Your only competition is who you were yesterday.",

    "❤️ Keep Learning. Keep Growing."
]

def get_quote(subjects=None):
    return random.choice(quotes)