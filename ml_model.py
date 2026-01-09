
def classify_risk(severity):
    if severity >= 7:
        return "High Risk"
    elif severity >= 4:
        return "Medium Risk"
    else:
        return "Low Risk"