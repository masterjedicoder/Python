import time

# 1. time.time()
# This function returns the current time in seconds since the epoch as a floating point number.
current_time = time.time()

# 2. time.ctime([secs])
# This function converts a time expressed in seconds since the epoch to a string representing local time.
local_time = time.ctime(current_time)

# 3. time.sleep(secs)
# This function suspends (delays) execution for the given number of seconds.
time.sleep(1)

# 4. time.gmtime([secs])
# This function converts a time expressed in seconds since the epoch to a struct_time in UTC.
gm_time = time.gmtime(current_time)

# 5. time.localtime([secs])
# This function converts a time expressed in seconds since the epoch to a struct_time in local time.
local_time_struct = time.localtime(current_time)

# 6. time.mktime(t)
# This function takes a time instant in the form of a struct_time (like the one returned by time.localtime) and returns the corresponding time in seconds since the epoch.
seconds_since_epoch = time.mktime(local_time_struct)

# 7. time.asctime([t])
# This function converts a struct_time (like the one returned by time.localtime or time.gmtime) to a string.
time_string = time.asctime(local_time_struct)

# 8. time.strftime(format[, t])
# This function converts a struct_time (like the one returned by time.localtime or time.gmtime) to a string according to a specified format.
formatted_time = time.strftime("%Y-%m-%d %H:%M:%S", local_time_struct)

# 9. time.strptime(string[, format])
# This function parses a string representing a time according to a format and returns the corresponding struct_time.
time_struct = time.strptime("30 Nov 00", "%d %b %y")

# 10. time.tzset()
# Note: This function is only available on Unix systems. It sets the time zone.

# 11. time.monotonic()
# This function returns the value (in fractional seconds) of a monotonic clock, i.e., a clock that cannot go backwards.
monotonic_time = time.monotonic()

# 12. time.perf_counter()
# This function returns the value (in fractional seconds) of a performance counter, i.e., a clock with the highest available resolution to measure a short duration.
perf_counter_time = time.perf_counter()

# 13. time.process_time()
# This function returns the value (in fractional seconds) of the sum of the system and user CPU time of the current process.
process_time = time.process_time()

# 14. time.thread_time()
# Note: This function is only available on some systems. It returns the value (in fractional seconds) of the sum of the system and user CPU time of the current thread.
