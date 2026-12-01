# Lessons Learned

+ When running a vlm you must encode the image to send it in base64.  At the terminal a command like `base64 -w 0 /path/to/photo.jpg`.  Within python you use `base64.b64encode(f.read()).decode("utf-8")` (f being your file handle)
