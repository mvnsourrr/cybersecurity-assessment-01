status_codes = [200, 401, 403, 401, 404]

for code in status_codes:
    print (code)

for code in status_codes:
    if code >= 400 and code < 500:
        print ("client error:", code)
