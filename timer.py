import re
import time

_HOURS = 24
_MINUTES = 60
_SECONDS = 60

def time_input_value():
	time_regex = r'^([0-9]{0,5}):([0-5]?[0-9])?:([0-5]?[0-9])?$'
	time_value = input("Insert time to count down (hours:minutes:seconds), if before and after ':' there is no number '0' automatically assigns: ")
	match = re.match(time_regex, time_value)
	try:
		return match.group(0)
	except AttributeError:
		print("Wrong parametres, please use numbers and ':' character ex. 9999:59:59")

def extract_time_value(time_value, regex): 
	new_value = re.search(regex, time_value).group(1)
	if new_value == '':
		return '0'
	else:
		return new_value 
		
def extract_in_tuplet(time_value):
	print(time_value)
	regex_hours = r'^([0-9]{0,5}):'
	regex_minutes = r':([0-9]{0,2}):'
	regex_seconds = r':([0-9]{0,2})$'
	hours = int(extract_time_value(time_value, regex_hours))
	minutes = int(extract_time_value(time_value, regex_minutes))
	seconds = int(extract_time_value(time_value, regex_seconds))
	return (hours, minutes, seconds)
	
def count_total_seconds(time_tuplet):
	return time_tuplet[0] * _MINUTES * _SECONDS + time_tuplet[1] * _SECONDS + time_tuplet[2]
	
def print_time_format(total_seconds, message = ""):
	hours = total_seconds // (_MINUTES * _SECONDS)
	total_seconds %= _MINUTES * _SECONDS 
	minutes = total_seconds // _MINUTES 
	seconds = total_seconds % _SECONDS
	print(f"{hours :02d}:{minutes :02d}:{seconds :02d}\n", message)
	
input_value = None
while not input_value:	
	input_value = time_input_value() 
time_tuplet = extract_in_tuplet(input_value)
total_seconds = count_total_seconds(time_tuplet)
while total_seconds >= 0:
	print_time_format(total_seconds)
	total_seconds = total_seconds - 1
	time.sleep(1)
print("You're time hass passed")
