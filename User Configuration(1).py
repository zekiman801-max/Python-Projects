def add_setting(settings_dict, pair):
    key = str(pair[0]).lower()
    value = str(pair[1]).lower()
    
    if key in settings_dict:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    
    settings_dict[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(settings_dict, pair):
    key = str(pair[0]).lower()
    value = str(pair[1]).lower()
    
    if key in settings_dict:
        settings_dict[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    
    return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings_dict, key):
    key_lower = str(key).lower()
    
    if key_lower in settings_dict:
        del settings_dict[key_lower]
        return f"Setting '{key_lower}' deleted successfully!"
    
    return "Setting not found!"

def view_settings(settings_dict):
    
    if not settings_dict:
        return "No settings available."
    
    output = "Current User Settings:\n"
    for key, value in settings_dict.items():
        
        output += f"{key.capitalize()}: {value}\n"
    return output


test_settings = {}


print(f"Empty check: {view_settings(test_settings)}", end="")


add_setting(test_settings, ("theme", "dark"))
add_setting(test_settings, ("NOTIFICATIONS", "enabled"))


print(view_settings(test_settings), end="")