status_messages = {
200: "OK",
401: "Unauthorized",
403: "Forbidden"
}

print (status_messages)
print (status_messages[401])

status_messages[404]= "Not Found"

print (status_messages)
print (status_messages[404])


status_messages[500]= "internal Server Error"

print (status_messages)
print (status_messages[500])
