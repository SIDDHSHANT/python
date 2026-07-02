def is_weekend(day):
    match day :
        case "sunday"| "saturday":
            return "its a weekend"
            
        case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
            return "its not a weekend"
        
        case _:
            return "Invalid input"
            
print(is_weekend("Friday"))