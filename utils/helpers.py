def format_size(size):

    if size < 1024:
        return f"{size} B"

    elif size < 1024 * 1024:
        return f"{size/1024:.2f} KB"

    elif size < 1024 * 1024 * 1024:
        return f"{size/(1024*1024):.2f} MB"

    return f"{size/(1024*1024*1024):.2f} GB"

def format_datetime(value):

    return value.strftime("%d-%m-%Y %H:%M")