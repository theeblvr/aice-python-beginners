string1 = "  pYTHON   is   FUN.  "
string2 = "  dATA   scIENCE   IS   aMAZing!  "

# Remove whitespaces and lower or title string method
clean_string1 = " ".join(string1.strip().lower().split())
clean_string2 = " ".join(string2.strip().title().split())

# Replace occurence of "python" with "Programming"
new_clean_string1 = clean_string1.replace("python", "Programming")

# Print the cleanly formatted strings
print(f"Original: {string1}")
print(f"Cleaned: {new_clean_string1}")

print(f"Original: {string2}")
print(f"Cleaned: {clean_string2}")
