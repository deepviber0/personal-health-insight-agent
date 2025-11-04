from datetime import datetime

def get_time_based_insight():
    
    current_hour = datetime.now().hour

    if 5 <= current_hour < 12:
        return "☀️ Good morning! Begin your day with hydration and mindfulness."
    elif 12 <= current_hour < 18:
        return "💪 Stay active! Take a short walk and keep your energy steady."
    else:
        return "🌙 Time to unwind — reduce screen time and rest well."
