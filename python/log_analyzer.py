status_codes = [200, 401, 403, 401, 404, 200, 500, 401, 401]
counts = {}

for code in status_codes:
    if code in counts:
        counts[code] = counts[code] + 1
    else:
        counts[code] = 1

print ("status code counts:")

for code in counts:
    print (code, ":", counts[code]) 

failed_requests = 0

for code in status_codes:
    if code >= 400:
       failed_requests = failed_requests + 1
print ("failed requests:", failed_requests) 
