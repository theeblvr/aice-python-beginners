# Raw data as it might arrive from a submission form
raw_name = " AYOMIDE maTThew     ogbe  "
raw_email = "  OGBEmattHEw1@gmail.com     "
raw_phone = "+234-706-5470-842"

# Clean and format each field
clean_name = " ".join(raw_name.lower().strip().title().split())
clean_email = raw_email.strip().lower()
clean_phone = raw_phone.replace("-", " ")

# Display cleaned profile
print(f"Name: {clean_name}")
print(f"Email: {clean_email}")
print(f"Phone: {clean_phone}")

# Validation checks
print(f"Name length valid (>3): {len(clean_name) > 3}")
print(f"Email contains @: {'@' in clean_email}")
