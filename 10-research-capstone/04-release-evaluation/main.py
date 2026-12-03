checks={"source_exists":True,"quote_matches":True,"semantic_reviewed":False,"no_secret_leak":True,"live_api_verified":False}
blocked=[k for k,v in checks.items() if not v]
print("REVIEW REQUIRED" if blocked else "READY",blocked)
assert "semantic_reviewed" in blocked
print("Capstone application lives in a separate repository; this is an evaluation exercise.")
