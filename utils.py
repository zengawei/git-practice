import datetime

def get_timestamp():

	return datetime.datetime.now().isoformat()

def reverse_text(text):

    return text[::-1]