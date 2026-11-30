ADVISORIES = {
 "Irrigation": {
   "Telugu": "పంటకు తగినంత నీరు అందించండి. మట్టి తేమను తనిఖీ చేయండి.",
   "Hindi": "फसल को पर्याप्त पानी दें। मिट्टी की नमी जाँचें।",
   "English": "Provide adequate water to crops. Check soil moisture regularly.",
 },
}
def get_advisories():
    return ADVISORIES
def list_categories():
    return [
        "Irrigation",
        "Crop Care",
        "Weather Precautions",
        "Soil Health",
        "Pest Awareness",
        "Harvesting",
    ]
def list_languages():
    return ["Telugu","Hindi","English","Tamil","Kannada","Malayalam","Marathi","Bengali"]
