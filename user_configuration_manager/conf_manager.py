def add_setting(settings, key_val):
    key = key_val[0].lower()
    value = key_val[1].lower()

    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    else:
        settings[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(settings, key_val):
    key = key_val[0].lower()
    value = key_val[1].lower()

    if key in settings:
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings, key):
    key = key.lower()

    if key in settings:
        settings.pop(key)
        return f"Setting '{key}' deleted successfully!"
    else:
        return f"Setting not found!"

def view_settings(settings):
    output = "Current User Settings:\n"
    if not settings:
        return f"No settings available."
    else:
        for key,value in settings.items():
            output += f"{key.title()}: {value}\n"
        return output


test_settings = {}
add_setting(test_settings, ('THEME', 'dark'))
add_setting(test_settings, ('notifications', 'ENABLED'))
add_setting(test_settings, ('Volume', 'High'))
print(view_settings(test_settings))

# Tests
print(add_setting({'theme': 'light'}, ('THEME', 'dark')))
print(add_setting({'theme': 'light'}, ('volume', 'high')), '\n')

print(update_setting({'theme': 'light'}, ('theme', 'dark')))
print(update_setting({'theme': 'light'}, ('volume', 'high')), '\n')

print(delete_setting({'theme': 'light'}, 'theme'))
print(delete_setting({'theme': 'light'}, 'volume'), '\n')

print(view_settings({'theme': 'light', 'notifications': 'disabled', 'volume': 'medium'}))
print(view_settings({}))