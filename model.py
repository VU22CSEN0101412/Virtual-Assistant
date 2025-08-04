def categorize_item(description):
    description = description.lower()
    if "laptop" in description or "computer" in description:
        return "Computers"
    elif "phone" in description or "mobile" in description:
        return "Mobiles"
    elif "television" in description or "tv" in description:
        return "Televisions"
    elif "camera" in description:
        return "Cameras"
    elif "headphone" in description or "earphone" in description:
        return "Audio"
    else:
        return "Other"
