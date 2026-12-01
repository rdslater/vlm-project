# Lessons Learned

+ When running a vlm you must encode the image to send it in base64.  At the terminal a command like `base64 -w 0 /path/to/photo.jpg`.  Within python you use `base64.b64encode(f.read()).decode("utf-8")` (f being your file handle)
+ The reason for `vlm/src/vlm` is that its `<github_repo>/src/<package_name>` and those two are often the same.  If one wants to create a package of this code later, this is best practice.  also don't forget to put an `__init__.py` file in src (it can be empty)

