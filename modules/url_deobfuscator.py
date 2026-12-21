def url_deobfuscator():

    url = input("\nObfuscated URL: ")

    clean = (
        url.replace("hxxp", "http")
           .replace("[.]", ".")
           .replace("(.)", ".")
    )

    print("\nExpanded URL:")
    print(clean)
