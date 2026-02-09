import malody

# Your API key here
API_KEY = "apikey"

# Test user ID
TOUID = 2

# Test each function
print("Testing malody.player.info():")
result = malody.player.info(TOUID, API_KEY)
print(result)

print("\nTesting malody.player.activity():")
result = malody.player.activity(TOUID, API_KEY)
print(result)

print("\nTesting malody.player.chart():")
result = malody.player.chart(TOUID, API_KEY)
print(result)

print("\nTesting malody.player.rank():")
result = malody.player.rank(TOUID, API_KEY)
print(result)

print("\nTesting malody.player.wiki():")
result = malody.player.wiki(TOUID, API_KEY)
print(result)